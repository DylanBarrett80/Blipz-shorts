import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'engine'))
from common3 import *
from common3 import _fn, _char, _tag, _dot, _star, _heart, _big
from gift_script import SCRIPT
NAME = 'gift'
CAPS = [l for l, _ in SCRIPT]
HOT = {"Christmas", "presents", "hop", "themselves.", "head!", "roof.", "snowman.", "Grandma!", "midnight,", "giggle.",
       "bow", "tiny", "elf!", "never", "opened!", "whole", "town", "together!", "elves", "cheered", "loudest!",
       "hops...", "gently!", "YOUR", "dream", "present?"}
DUR = durations(NAME, 10, [3.6, 3.0, 4.2, 2.8, 3.0, 3.6, 3.6, 2.4, 3.0, 3.4])
START = list(np.cumsum([0]+DUR[:-1]))
HERO = dict(shirt=(110,180,250), hat='beanie', hatcol=(232,64,84), hair=(110,60,35))
TOWN = [dict(shirt=(120,200,120), hat='beanie', hatcol=(250,200,60), hair=(235,200,90)),
        dict(shirt=(150,120,230), hat=None, hair=(40,35,45)),
        dict(shirt=(240,140,90), hat='cap', hatcol=(90,150,240), hair=(180,80,50)),
        dict(shirt=(90,200,200), hat=None, hair=(60,40,30)),
        dict(shirt=(250,210,90), hat='beanie', hatcol=(170,120,230), hair=(90,60,40))]
GRANDMA = dict(shirt=(200,110,170), hat=None, hair=(225,225,235), pants=(110,80,120))
WRAPS = [((232,64,84), (255,220,80)), ((70,170,110), (250,250,255)), ((90,140,240), (255,200,60)),
         ((250,190,60), (230,60,80)), ((170,110,230), (120,230,200)), ((250,140,190), (255,255,255))]

# ---------- props ----------
def draw_gift(d, x, y, U, wrap=0, lid=0.0, squash=0.0, t=0.0, face=False):
    """Wrapped present, base at (x, y). lid: 0 closed -> 1 popped off. squash: landing squash."""
    col, rib = WRAPS[wrap % len(WRAPS)]
    lw = max(3, int(U*0.06))
    w = 0.85*U*(1+0.18*squash); h = 1.25*U*(1-0.22*squash)
    rr(d, x-w, y-h, x+w, y, 0.08*U, col, lw)
    d.rectangle([x-0.13*U, y-h+lw, x+0.13*U, y-lw], fill=rib)
    for k in range(3):  # little dots on the paper
        d.ellipse([x-0.6*U+k*0.3*U-0.05*U, y-h*0.35-0.05*U, x-0.6*U+k*0.3*U+0.05*U, y-h*0.35+0.05*U], fill=lit(col, 1.3))
    # lid + bow
    ly = y-h-lid*1.9*U; lx = x+lid*0.9*U; a = lid*0.7
    lw2 = w+0.12*U; lh = 0.32*U
    pts = [(-lw2, -lh), (lw2, -lh), (lw2, 0), (-lw2, 0)]
    ca, sa = math.cos(a), math.sin(a)
    if lid < 0.9: poly(d, [(lx+px*ca-py*sa, ly+px*sa+py*ca) for px, py in pts], shd(col, 0.92), lw)
    else:  # open box: show the dark inside
        d.rectangle([x-w+lw, y-h+lw, x+w-lw, y-h+0.18*U], fill=shd(col, 0.55))
    bx, by = lx+0.0*ca-(-lh)*sa, ly+0.0*sa+(-lh)*ca
    if lid < 0.5:
        for sg in (-1, 1):
            ell(d, bx+sg*0.45*U-0.32*U, by-0.55*U, bx+sg*0.45*U+0.32*U, by-0.05*U, rib, lw)
        ell(d, bx-0.17*U, by-0.32*U, bx+0.17*U, by+0.02*U, lit(rib, 1.1), lw)
    if face:  # giggling eyes peeking through the paper
        for sg in (-1, 1): d.arc([x+sg*0.42*U-0.14*U, y-h*0.62-0.1*U, x+sg*0.42*U+0.14*U, y-h*0.62+0.14*U], 200, 340, fill=K, width=lw)
_gift = _fn(draw_gift)

def draw_elf(d, x, y, U, t=0.0, mood='happy', arms='down', phase=0.0):
    """Tiny baby elf standing at (x, y) ~2.3U tall."""
    lw = max(3, int(U*0.06)); green = (70,180,100); dkg = (40,130,70)
    jump = abs(math.sin(t*6+phase))*0.25*U if arms == 'cheer' else 0
    y = y-jump
    for sg in (-1, 1):  # legs + curly shoes
        rr(d, x+sg*0.22*U-0.1*U, y-0.55*U, x+sg*0.22*U+0.1*U, y-0.1*U, 0.05*U, (230,60,70), lw, shade=False, gloss=False)
        poly(d, [(x+sg*0.22*U-0.16*U, y-0.15*U), (x+sg*0.22*U+sg*0.36*U, y-0.12*U), (x+sg*0.22*U+sg*0.42*U, y-0.32*U), (x+sg*0.22*U+0.16*U*sg, y)], dkg, lw)
    # arms
    s = math.sin(t*9+phase)
    if arms == 'cheer': ang = (-(2.5+0.3*s), 2.5+0.3*s)
    elif arms == 'wave': ang = (-0.15, 2.4+0.45*s)
    elif arms == 'hug': ang = (-0.9, 0.9)
    else: ang = (-0.2, 0.2)
    for sg, a in ((-1, ang[0]), (1, ang[1])):
        capsule(d, x+sg*0.42*U, y-1.25*U, 0.6*U, 0.26*U, a, SKIN, lw)
        capsule(d, x+sg*0.42*U, y-1.25*U, 0.32*U, 0.3*U, a, green, lw)
    rr(d, x-0.48*U, y-1.45*U, x+0.48*U, y-0.5*U, 0.25*U, green, lw)
    d.rectangle([x-0.46*U, y-0.85*U, x+0.46*U, y-0.72*U], fill=(60,40,40))
    d.rectangle([x-0.09*U, y-0.86*U, x+0.09*U, y-0.71*U], fill=(255,220,80))
    for k in range(5):  # collar zigzag
        d.polygon([(x-0.45*U+k*0.18*U, y-1.45*U), (x-0.36*U+k*0.18*U, y-1.25*U), (x-0.27*U+k*0.18*U, y-1.45*U)], fill=dkg)
    # head
    hx, hy = x, y-2.0*U; r = 0.58*U
    for sg in (-1, 1):  # pointy ears
        poly(d, [(hx+sg*0.48*U, hy-0.12*U), (hx+sg*1.0*U, hy-0.42*U), (hx+sg*0.5*U, hy+0.18*U)], SKIN, lw)
        d.polygon([(hx+sg*0.55*U, hy-0.07*U), (hx+sg*0.85*U, hy-0.3*U), (hx+sg*0.56*U, hy+0.08*U)], fill=(245,170,150))
    ell(d, hx-r, hy-r, hx+r, hy+r, SKIN, lw)
    # eyes
    for sg in (-1, 1):
        ex, ey = hx+sg*0.22*U, hy-0.02*U; er = 0.13*U
        if mood == 'happy': d.arc([ex-er, ey-er, ex+er, ey+er], 200, 340, fill=K, width=lw+1)
        else:
            d.ellipse([ex-er, ey-er*1.3, ex+er, ey+er*1.3], fill=K)
            d.ellipse([ex-er*0.6, ey-er*0.95, ex-er*0.05, ey-er*0.35], fill=(255,255,255))
            if mood == 'sad': d.line([ex-er*1.3, ey-er*2.0+sg*0.05*U, ex+er*1.3, ey-er*2.0-sg*0.05*U], fill=K, width=lw)
        d.ellipse([hx+sg*0.36*U-0.1*U, hy+0.16*U, hx+sg*0.36*U+0.1*U, hy+0.27*U], fill=(250,150,160))
    if mood == 'sad': d.arc([hx-0.13*U, hy+0.25*U, hx+0.13*U, hy+0.42*U], 200, 340, fill=K, width=lw)
    elif mood == 'wow': d.ellipse([hx-0.08*U, hy+0.2*U, hx+0.08*U, hy+0.4*U], fill=(110,40,60), outline=OL)
    else: d.chord([hx-0.18*U, hy+0.1*U, hx+0.18*U, hy+0.38*U], 0, 180, fill=(110,40,60), outline=OL)
    # pointy striped hat with bell, leaning to one side
    flop = math.sin(t*4+phase)*0.12*U
    L0 = (hx-0.62*U, hy-0.3*U); R0 = (hx+0.62*U, hy-0.3*U); tip = (hx+0.5*U+flop, hy-1.5*U)
    poly(d, [L0, R0, tip], (232,60,72), lw)
    for q in (0.3, 0.62):
        a = (lerp(L0[0], tip[0], q), lerp(L0[1], tip[1], q)); b = (lerp(R0[0], tip[0], q), lerp(R0[1], tip[1], q))
        a2 = (lerp(L0[0], tip[0], q+0.13), lerp(L0[1], tip[1], q+0.13)); b2 = (lerp(R0[0], tip[0], q+0.13), lerp(R0[1], tip[1], q+0.13))
        d.polygon([a, b, b2, a2], fill=(255,255,255))
    rr(d, hx-0.66*U, hy-0.45*U, hx+0.66*U, hy-0.22*U, 0.1*U, (255,255,255), lw, shade=False, gloss=False)
    ell(d, tip[0]-0.17*U, tip[1]-0.17*U, tip[0]+0.17*U, tip[1]+0.17*U, (255,215,70), lw)
_elf = _fn(draw_elf)

def draw_xtree(d, x, y, U, t=0.0):
    lw = max(3, int(U*0.05))
    rr(d, x-0.35*U, y-1.0*U, x+0.35*U, y, 0.06*U, (110,76,52), lw, shade=False, gloss=False)
    for i, (w, h, yy) in enumerate(((2.6, 2.4, -0.6), (2.1, 2.3, -2.1), (1.5, 2.2, -3.5))):
        poly(d, [(x-w*U, y+yy*U), (x+w*U, y+yy*U), (x, y+(yy-h)*U)], (52,150,90) if i % 2 == 0 else (60,166,100), lw)
    rng = np.random.default_rng(4)
    for j in range(16):
        lx = x+rng.uniform(-1.8, 1.8)*U*(1-j/18); ly = y-rng.uniform(0.9, 5.0)*U
        c = [(255,90,90), (255,220,80), (120,200,255), (150,255,150)][j % 4]
        d.ellipse([lx-0.13*U, ly-0.13*U, lx+0.13*U, ly+0.13*U], fill=c if math.sin(t*5+j) > -0.3 else shd(c, 0.5))
    pts = []
    for k in range(10):
        a = -math.pi/2+k*math.pi/5; r = 0.55*U if k % 2 == 0 else 0.25*U
        pts.append((x+math.cos(a)*r, y-6.1*U+math.sin(a)*r))
    poly(d, pts, (255,220,70), lw)
_xtree = _fn(draw_xtree)

def draw_sm(d, x, y, U, **kw): draw_snowman(d, x, y, U, **kw)
_snowman = _fn(draw_sm)
_snowh = _fn(draw_snowhouse); _pine = _fn(draw_snowpine)
_house = _fn(draw_snowhouse)
def _clock(d, x, y, k): nametag(d, x, y, k*1.3, "12:00", (255,236,140))
def _hee(d, x, y, k, s=1.0): nametag(d, x, y, k*s, "hee hee!", (255,236,140))
def snow_ground(cx, cz, par): return (220,228,250) if par else (206,216,244)
def day_ground(cx, cz, par): return (246,250,255) if par else (232,238,252)

def street(S, t, day=False):
    S.hills([(-100, (150,160,210) if not day else (214,228,250), 20, 1), (-80, (180,190,230) if not day else (232,240,255), 12, 2)])
    S.ground(day_ground if day else snow_ground, size=2.0, n=24)
    walls = [(250,190,190), (190,220,250), (250,230,160), (190,240,200), (230,200,250), (250,210,170)]
    for i, x in enumerate((-20, -11, -2, 7, 16, 25)): S.add((x, 0, -10), _snowh, wall=walls[i], warm=not day)
    for x in (-24, -15.5, 11.5, 20.5): S.add((x, 0, -7.5), _pine, s=1.0)
    if not day: snowfall(S, t, n=60)
def mk(cam, tgt, t, day=False):
    if day: return Scene(cam, tgt, t, amb=(255,253,250), haze=(214,230,250), rain=0.0)
    return Scene(cam, tgt, t, amb=(232,230,255), haze=(70,70,130), rain=0.0)

def hopper(S, pos, t, wrap, s=1.0, ph=0.0, height=1.6, speed=5.0, shadow=True, face=False):
    """A present hopping in place: returns its current height."""
    q = (t*speed/math.pi+ph) % 1.0
    hgt = math.sin(math.pi*q)*height*s
    sq = max(0.0, 1-q*6) if q < 0.17 else 0.0
    if shadow: S.shadow((pos[0], 0, pos[2]), 0.8*s*(1-0.3*hgt/max(0.1, height*s)))
    S.add((pos[0], pos[1]+hgt, pos[2]), _gift, s=s, wrap=wrap, squash=sq, t=t, face=face)
    return hgt

def build(si, t, p):
    T = START[si]+t; sky = snow_sky(T) if si in (3, 4, 5) else summer_sky(T)
    if si == 0:
        S = mk((lerp(-0.3, 0.3, p), 3.8, lerp(9.0, 8.2, ease(p))), (0, 3.6, -2), t, True); street(S, t, True)
        for k, (x, z) in enumerate(((-3.6, -2.6), (-2.0, -5.0), (2.4, -4.8), (3.8, -2.4), (0.4, -7.0))):
            hopper(S, (x, 0, z), t, k, 1.0, ph=k*0.27, height=2.0)
        for k, (px, pz) in enumerate(((-3.3, 0.2), (3.3, 0.2))):
            kid(S, (px, 0, pz), t, 1.0, anim='point', mood='shock', phase=k*1.3, fx=-1 if px > 0 else 1, **TOWN[k])
        kid(S, (0.0, 0, 2.0), t, 1.2, anim='hands', mood='shock', phase=0.4, **HERO)
        hopper(S, (1.9, 0, 2.3), t, 5, 0.8, ph=0.5, height=1.3, speed=6.0)
        if t > 0.3: S.add((0, 9.6, -4), _big, text="?!", s=0.9, col=(255,236,140))
        return S, sky, 'sum'
    if si == 1:
        S = mk((0.3, 3.6, lerp(7.6, 7.0, ease(p))), (0.3, 3.4, -1), t, True); street(S, t, True)
        land = 1.2; hs = 1.15; hpos = (0.0, 0, 0.6)
        kid(S, hpos, t, hs, anim='flail' if t > land else 'point', mood='shock', fx=1, phase=0.3, **HERO)
        top = hpos[1]+3.55*hs
        if t < land:
            q = t/land; gx = lerp(5.5, 0.0, q); gy = lerp(0, top, q)+math.sin(math.pi*q)*2.8
            S.shadow((gx, 0, 0.7), 0.7)
            S.add((gx, gy, 0.7), _gift, s=0.8, wrap=0, t=t)
        else:
            tt = t-land; sq = max(0.0, 1-tt*4)
            S.add((math.sin(t*20)*0.05*sq, top-0.05, 0.7), _gift, s=0.8, wrap=0, squash=sq, t=t)
            if tt < 0.4: sparkle(S, (0, top+0.6, 0.8), tt*2.5, col=(255,240,180))
            S.add((0.3, 6.9, 0.2), _big, text="HEY!", s=0.5, col=(255,236,140))
        kid(S, (-4.2, 0, -0.6), t, 1.0, anim='point', mood='joy', fx=1, phase=1.1, **TOWN[2])
        return S, sky, 'sum'
    if si == 2:
        n = 3; seg = min(2, int(t/(DUR[2]/n))); tt = t-seg*DUR[2]/n
        pop_ = 1.0+0.12*max(0, 1-tt*5)
        if seg == 0:
            S = mk((0.0, 5.6, 8.0), (0, 5.4, -4), t, True); street(S, t, True)
            S.add((0, 0, -4.0), _house, wall=(250,200,170), warm=False)
            hopper(S, (0, 6.6, -4.0), t, 2, 1.4*pop_, height=1.0, shadow=False)
            kid(S, (2.4, 0, 0.6), t, 1.0, anim='point', mood='shock', fx=-1, phase=0.3, **HERO)
            label = "ON THE ROOF!"
        elif seg == 1:
            S = mk((0.0, 3.6, 8.0), (0, 3.6, -2), t, True); street(S, t, True)
            S.shadow((-0.4, 0, -1.5), 1.2)
            S.add((-0.4, 0, -1.5), _snowman, s=1.0, tiny=True, t=t)
            hopper(S, (-0.4, 4.3, -1.45), t, 3, 0.8*pop_, height=0.6, speed=7.0, shadow=False)
            kid(S, (3.0, 0, 0.6), t, 1.0, anim='flail', mood='joy', fx=-1, phase=0.3, **HERO)
            label = "A SNOWMAN!"
        else:
            S = mk((0.0, 3.4, 7.4), (0, 3.4, -1), t, True); street(S, t, True)
            gs = 1.05; gp = (-0.6, 0, 0.2)
            kid(S, gp, t, gs, anim='hands', mood='shock', phase=0.2, **GRANDMA)
            hopper(S, (gp[0], gp[1]+3.2*gs, gp[2]+0.1), t, 4, 0.75*pop_, height=0.5, speed=7.0, shadow=False)
            kid(S, (3.0, 0, 0.9), t, 1.0, anim='cheer', mood='joy', fx=-1, phase=0.3, **HERO)
            label = "GRANDMA?!"
        S.add((0, 10.2 if seg == 0 else 8.4, -2.0), _big, text=label, s=0.5, col=(255,236,140))
        return S, sky, 'sum'
    if si == 3:
        S = mk((lerp(0.6, 0.0, p), 3.4, lerp(7.8, 6.8, ease(p))), (-0.4, 3.0, -2), t); street(S, t)
        S.add((-2.8, 0, -3.6), _xtree, s=0.9, t=t)
        S.glow((-2.8, 2.8, -3.3), 3.2, (255,210,140), 0.45)
        w = min(1.0, t/1.0)
        S.shadow((-0.6, 0, -1.4), 0.9)
        S.add((-0.6+math.sin(t*30)*0.12*w, 0, -1.4), _gift, s=1.0, wrap=0, squash=0.15*abs(math.sin(t*14))*w, t=t, face=t > 0.8)
        if t > 0.9: S.add((-0.6, 3.1+0.1*math.sin(t*8), -1.3), _hee, s=0.8)
        S.add((-2.8, 8.4, -3.4), _clock)
        kid(S, (2.6, 0, 0.6), t, 1.05, anim='reach', mood='scared', fx=-1, look=-1, phase=0.3, **HERO)
        return S, sky, 'night'
    if si == 4:
        S = mk((0.0, 3.4, lerp(7.4, 6.6, ease(p))), (-0.4, 3.2, -2), t); street(S, t)
        S.add((-2.8, 0, -3.6), _xtree, s=0.9, t=t)
        S.glow((-2.8, 2.8, -3.3), 3.2, (255,210,140), 0.45)
        lid = ease(min(1, max(0, (t-0.25)/0.35)))
        S.shadow((-0.6, 0, -1.4), 0.9)
        S.add((-0.6, 0, -1.4), _gift, s=1.0, wrap=0, lid=lid, t=t)
        q = ease(min(1, max(0, (t-0.35)/0.5)))
        ey = lerp(0.3, 1.25, q)+math.sin(math.pi*q)*1.3
        if t > 0.35: S.add((-0.6, ey, -1.35), _elf, s=0.85, t=t, mood='wow' if t < 1.4 else 'happy', arms='cheer' if t > 1.0 else 'down')
        if 0.25 < t < 1.3: sparkle(S, (-0.6, 2.0, -1.2), (t-0.25)*1.0, col=(255,240,180))
        kid(S, (2.6, 0, 0.6), t, 1.05, anim='flail', mood='shock', fx=-1, phase=0.3, **HERO)
        if 0.25 < t < 1.2: S.add((-0.6, 7.4, -1.6), _big, text="POP!", s=0.5, col=(255,236,140))
        return S, sky, 'night'
    if si == 5:
        S = mk((0.0, 2.6, lerp(5.0, 4.4, ease(p))), (0.0, 2.4, -1), t); street(S, t)
        for k, (x, z, s) in enumerate(((-3.2, -3.0, 0.9), (-2.0, -3.6, 0.7), (2.6, -3.2, 0.9), (3.6, -2.4, 0.7), (-3.6, -1.8, 0.7))):
            S.add((x, 0, z), _gift, s=s, wrap=k+1, t=t)
        S.add((2.6, 1.15*0.9, -3.2), _gift, s=0.6, wrap=4, t=t)
        S.shadow((0, 0, -0.4), 1.0)
        S.add((0, 0, -0.4), _gift, s=1.0, wrap=0, lid=1.0, t=t)
        S.add((0.0, 1.2, -0.35), _elf, s=1.0, t=t, mood='sad', arms='hug')
        return S, sky, 'night'
    if si == 6:
        S = mk((lerp(-0.6, 0.6, p), 4.6, lerp(12.0, 11.0, ease(p))), (0, 4.0, -3), t, True); street(S, t, True)
        S.add((0, 0, -5.0), _xtree, s=1.3, t=t)
        S.glow((0, 4.0, -4.6), 4.0, (255,220,150), 0.35)
        spots = [(-5.0, 1.2), (-2.6, 2.6), (2.6, 2.6), (5.0, 1.2), (-6.8, -1.0), (6.8, -1.0)]
        for k, (px, pz) in enumerate(spots):
            who = HERO if k == 1 else (GRANDMA if k == 5 else TOWN[k % 5])
            kid(S, (px, 0, pz), t, 1.0, anim='cheer', mood='joy', phase=k*1.1, **who)
            gx = px+1.4*(1 if px < 0 else -1); open_t = 0.3+k*0.28
            lid = ease(min(1, max(0, (t-open_t)/0.35)))
            S.add((gx, 0, pz+0.3), _gift, s=0.8, wrap=k, lid=lid, t=t)
            if t > open_t+0.15:
                eq = ease(min(1, (t-open_t-0.15)/0.4))
                S.add((gx, lerp(0.2, 0.95, eq), pz+0.35), _elf, s=0.62, t=t, mood='happy', arms='cheer', phase=k)
            if 0 < t-open_t < 0.9: sparkle(S, (gx, 1.2, pz+0.4), (t-open_t)*1.1, col=(255,240,180))
        return S, sky, 'sum'
    if si == 7:
        S = mk((0.0, 3.0, lerp(7.8, 7.2, ease(p))), (0, 2.8, -1), t, True); street(S, t, True)
        for k, px in enumerate((-4.2, -1.4, 1.4, 4.2)):
            kid(S, (px*1.1, 0, -3.4), t, 1.0, anim='wave', mood='joy', phase=k*1.1, **(HERO if k == 1 else TOWN[k]))
        for k, (x, z) in enumerate(((-2.1, 0.0), (0.0, 0.6), (2.1, 0.0))):
            S.add((x, 0, z), _gift, s=0.8, wrap=k+2, lid=1.0, t=t)
            S.add((x, 0.95, z+0.05), _elf, s=0.8, t=t, mood='happy', arms='cheer', phase=k*1.7)
        if t > 0.3: hearts(S, 0, 5.8, 0, t, 4, 1.6)
        for k in range(18):
            rng = np.random.default_rng(k)
            S.add((rng.uniform(-5, 5), 7-((t*2+rng.uniform(0, 7)) % 7), rng.uniform(-1, 1)), _dot, size=0.1, col=WRAPS[k % 6][0])
        return S, sky, 'sum'
    if si == 8:
        S = mk((0.2, 3.4, lerp(7.6, 7.0, ease(p))), (0.2, 3.0, -1), t, True); street(S, t, True)
        half = DUR[8]*0.45
        kid(S, (-1.6, 0, 0.4), t, 1.1, anim='point' if t < half else 'reach', mood='joy', fx=1, phase=0.3, **HERO)
        if t < half:
            hopper(S, (1.4, 0, 0.6), t, 0, 0.9, height=1.2)
        else:
            q = ease(min(1, (t-half)/0.5))
            S.shadow((1.4, 0, 0.6), 0.8)
            S.add((1.4, 0, 0.6), _gift, s=0.9, wrap=0, lid=q, t=t)
            S.add((1.4, lerp(0.3, 1.05, q), 0.65), _elf, s=0.75, t=t, mood='happy', arms='wave')
            if t-half < 0.9: sparkle(S, (1.4, 1.8, 0.7), (t-half)*1.1, col=(255,240,180))
        return S, sky, 'sum'
    S = mk((0, 3.8, lerp(8.6, 8.0, ease(p))), (0, 3.6, -2), t, True); street(S, t, True)
    S.add((0, 0, -4.5), _xtree, s=1.1, t=t)
    kid(S, (-2.4, 0, 0.6), t, 1.15, anim='cheer', mood='joy', phase=0.3, **HERO)
    S.add((1.2, 0, 1.0), _gift, s=0.85, wrap=0, lid=1.0, t=t)
    S.add((1.2, 1.0, 1.05), _elf, s=0.85, t=t, mood='happy', arms='wave')
    kid(S, (3.2, 0, -0.8), t, 1.0, anim='wave', mood='joy', phase=1.1, **GRANDMA)
    return S, sky, 'sum'

def frame(si, t, p): return frame_generic(__import__(__name__), si, t, p)
def ending(img, t):
    chips(img, t, [("A puppy", (255,230,140)), ("A bike", (180,220,255)), ("Video game", (200,190,255)), ("Slime", (180,240,170)),
                   ("A kitten", (255,200,230)), ("A robot", (255,200,150))])
TESTPTS = [(0, 0.0), (0, 1.6), (1, 0.6), (1, 2.2), (2, 0.6), (2, 2.0), (2, 3.4), (3, 1.4), (4, 0.4), (4, 1.6), (5, 1.8), (6, 0.6), (6, 2.6), (7, 1.2), (8, 1.4), (9, 2.4)]

def audio():
    A = Audio(__import__(__name__)); S_ = START; tot = A.total
    sc = [659.3, 784, 880, 987.8, 1174.7, 1318.5]
    groove(A, 0, S_[3], sc, [82.4, 110, 98, 82.4], 120, [[0,-1,2,-1,4,-1,2,-1,3,-1,1,-1,2,-1,-1,-1]], v=0.09)
    for k in range(int(S_[1]/0.45)): pop(A, 0.1+k*0.45, 0.18)  # hopping boxes
    whoosh(A, S_[1]+0.2, 0.35); thud(A, S_[1]+1.2, 0.5); ding(A, S_[1]+1.25, 1568, 0.12)
    for k in range(3): pop(A, S_[2]+k*DUR[2]/3+0.05, 0.35); ding(A, S_[2]+k*DUR[2]/3+0.1, [988, 1175, 1568][k], 0.12)
    tension(A, S_[3], S_[4]+0.3, 73.4, 0.12)
    for q in range(8): A.put(A.sfx, pluck(1975.5+q*60, 0.12, 0.05), S_[3]+0.9+q*0.16)  # giggle
    riser(A, S_[4]-0.3, 0.55, 0.2); pop(A, S_[4]+0.28, 0.45)
    for j, f in enumerate((1568, 1975.5, 2349.3)): ding(A, S_[4]+0.4+j*0.08, f, 0.13)
    for i, f in enumerate((440, 415, 392, 370)): A.put(A.mus, pluck(f, 0.9, 0.08), S_[5]+0.2+i*0.5)
    groove(A, S_[6], tot, sc, [82.4, 110, 98, 82.4], 126,
           [[0,-1,2,-1,3,-1,4,-1,5,-1,4,-1,3,-1,2,-1], [3,-1,4,-1,5,-1,4,-1,3,-1,2,-1,0,-1,2,-1]], v=0.11)
    for k in range(6): pop(A, S_[6]+0.35+k*0.28, 0.3)
    cheer(A, S_[6]+1.2, DUR[6]-1.3); cheer(A, S_[7]+0.1, DUR[7]-0.2)
    for k in range(int(DUR[7]/0.25)): ding(A, S_[7]+k*0.25, [1568, 1975.5, 2349.3, 1975.5][k % 4], 0.06)
    for k in range(int(DUR[8]/0.45)): pop(A, S_[8]+0.1+k*0.45, 0.15)
    for j, f in enumerate((1318.5, 1568, 1975.5)): ding(A, S_[9]+0.5+j*0.12, f, 0.16)
    finish_audio(A, f"{V3}/gift_mix.wav")

if __name__ == "__main__": main(__import__(__name__))
