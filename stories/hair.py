import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'engine'))
from common3 import *
from common3 import _fn, _char, _tag, _dot, _star, _heart, _big
from hair_script import SCRIPT
NAME = 'hair'
CAPS = [l for l, _ in SCRIPT]
HOT = {"crazy", "hairstyle", "morning.", "picture", "day!", "pretended", "midnight,", "snip,", "snip.", "spiky", "pillow.", "porcupine,", "comb!", "hairdresser.", "spikes.", "slept.", "amazing.", "purpose.", "hair."}
DUR = durations(NAME, 11, [4.2, 2.6, 2.6, 3.0, 2.8, 3.0, 4.2, 3.0, 3.0, 4.0, 3.6])
START = list(np.cumsum([0]+DUR[:-1]))
SKY = dict(shirt=(250,190,60), hat=None, hair=(120,60,40))
HAIRC = (120,60,40)

# ---------- props ----------
def draw_hairdo(d, x, y, U, style='tower', col=HAIRC, t=0.0, grow=1.0):
    lw = max(3, int(U*0.06)); g = max(0.05, grow)
    if style == 'tower':
        for i in range(5):
            w = (0.62-i*0.11)*U; h = 0.55*U*g; yy = y-i*0.5*U*g+0.1*U; sw = math.sin(t*4+i)*0.08*U*i
            ell(d, x-w+sw, yy-h, x+w+sw, yy, lerpc(col, (255,140,200), i/5), lw)
        star4(d, x+math.sin(t*4+5)*0.4*U, y-2.8*U*g, 0.1*U, (255,250,200))
    elif style == 'pineapple':
        ell(d, x-0.62*U, y-0.9*U*g, x+0.62*U, y+0.2*U, (250,200,60), lw)
        for k in range(5): d.line([x-0.4*U+k*0.2*U, y-0.8*U*g, x-0.2*U+k*0.2*U, y+0.1*U], fill=(200,140,40), width=max(2, lw//2))
        for k in range(5):
            a = -math.pi/2+(k-2)*0.38+0.06*math.sin(t*5+k)
            ex, ey = x+math.cos(a)*1.4*U*g, y-0.8*U*g+math.sin(a)*1.4*U*g
            poly(d, [(x-0.15*U, y-0.8*U*g), (ex, ey), (x+0.15*U, y-0.8*U*g)], (90,190,90), max(2, lw//2))
    elif style == 'rainbow':
        cols = [(240,80,80), (250,160,60), (250,220,70), (100,200,100), (80,150,240), (160,100,220)]
        for i, c in enumerate(cols):
            r = (1.3-i*0.13)*U*g
            d.pieslice([x-r-lw, y-r-lw, x+r+lw, y+r*0.2+lw], 180, 360, fill=OL); d.pieslice([x-r, y-r, x+r, y+r*0.2], 180, 360, fill=c)
    elif style == 'puffs':
        for sg in (-1, 1):
            cx = x+sg*0.75*U; cy = y-0.4*U*g; r = 0.6*U*g
            ell(d, cx-r, cy-r, cx+r, cy+r, (250,140,190), lw)
        ell(d, x-0.55*U, y-0.4*U, x+0.55*U, y+0.2*U, (250,140,190), lw)
    elif style == 'spikes':
        for k in range(7):
            a = -math.pi/2+(k-3)*0.3; L = (1.3-abs(k-3)*0.15)*U*g
            poly(d, [(x+math.cos(a+1.4)*0.25*U, y+math.sin(a+1.4)*0.15*U), (x+math.cos(a)*L, y+math.sin(a)*L), (x+math.cos(a-1.4)*0.25*U, y+math.sin(a-1.4)*0.15*U)], (80,200,240), max(2, lw//2))
    elif style == 'long':
        rr(d, x-0.75*U, y-0.2*U, x+0.75*U, y+2.4*U, 0.4*U, (250,220,120), lw, shade=False)
        ell(d, x-0.7*U, y-0.5*U, x+0.7*U, y+0.4*U, (250,220,120), lw)
def draw_porc(d, x, y, U, t=0.0, mood='happy', comb=True, dark=False, scissors=False, mirror=False, hop=0.0):
    lw = max(3, int(U*0.06)); y = y-abs(math.sin(t*7))*hop*U
    fur = (40,36,60) if dark else (150,100,70); quill = (30,28,48) if dark else (110,70,50); tip = (30,28,48) if dark else (250,240,220)
    face = (40,36,60) if dark else (250,220,180)
    for k in range(13):
        a = math.pi*(1.05+0.9*k/12); L = 1.45*U+0.08*U*math.sin(t*6+k)
        bx, by = x+math.cos(a)*0.75*U, y-0.85*U+math.sin(a)*0.7*U
        ex, ey = x+math.cos(a)*L, y-0.85*U+math.sin(a)*L*0.95
        d.line([bx, by, ex, ey], fill=OL, width=lw+5); d.line([bx, by, ex, ey], fill=quill, width=lw+1)
        d.ellipse([ex-0.08*U, ey-0.08*U, ex+0.08*U, ey+0.08*U], fill=tip)
    ell(d, x-0.95*U, y-1.75*U, x+0.95*U, y, fur, lw)
    ell(d, x-0.62*U, y-1.45*U, x+0.62*U, y-0.15*U, face, max(2, lw//2))
    for sg in (-1, 1): ell(d, x+sg*0.5*U-0.2*U, y-0.15*U, x+sg*0.5*U+0.2*U, y+0.1*U, fur, max(2, lw//2))
    ey = y-0.95*U
    for sg in (-1, 1):
        cx = x+sg*0.25*U
        if dark: d.ellipse([cx-0.13*U, ey-0.1*U, cx+0.13*U, ey+0.1*U], fill=(255,236,120))
        elif mood == 'happy': d.arc([cx-0.13*U, ey-0.1*U, cx+0.13*U, ey+0.13*U], 200, 340, fill=K, width=lw)
        else:
            d.ellipse([cx-0.12*U, ey-0.15*U, cx+0.12*U, ey+0.15*U], fill=K); d.ellipse([cx-0.07*U, ey-0.11*U, cx-0.01*U, ey-0.04*U], fill=(255,255,255))
            if mood == 'sad':
                d.line([cx-0.17*U, ey-0.25*U+sg*0.05*U, cx+0.17*U, ey-0.25*U-sg*0.05*U], fill=K, width=lw)
                q = (t*1.1+(0.5 if sg > 0 else 0)) % 1; d.ellipse([cx-0.05*U, ey+0.17*U+q*0.4*U, cx+0.05*U, ey+0.3*U+q*0.4*U], fill=(130,205,255))
        if not dark: d.ellipse([x+sg*0.42*U-0.1*U, ey+0.17*U, x+sg*0.42*U+0.1*U, ey+0.27*U], fill=(250,150,160))
    if not dark:
        d.ellipse([x-0.1*U, ey+0.12*U, x+0.1*U, ey+0.26*U], fill=(220,90,110))
        if mood == 'sad': d.arc([x-0.12*U, ey+0.36*U, x+0.12*U, ey+0.5*U], 200, 340, fill=K, width=max(2, lw-1))
        else: d.arc([x-0.14*U, ey+0.2*U, x+0.14*U, ey+0.42*U], 20, 160, fill=K, width=max(2, lw-1))
    hx, hy = x+0.95*U, y-0.85*U+0.1*U*math.sin(t*8)
    ell(d, hx-0.17*U, hy-0.17*U, hx+0.17*U, hy+0.17*U, fur, max(2, lw//2))
    if comb and not dark:
        rr(d, hx-0.05*U, hy-0.9*U, hx+0.35*U, hy-0.1*U, 0.06*U, (90,170,240), max(2, lw//2), shade=False, gloss=False)
        for k in range(5): d.line([hx+0.35*U, hy-0.82*U+k*0.16*U, hx+0.6*U, hy-0.82*U+k*0.16*U], fill=(90,170,240), width=max(2, lw//2))
    if scissors and not dark:
        o = 0.35*abs(math.sin(t*12))
        for sg in (-1, 1):
            d.line([hx-0.95*U*0+(-1.9)*U+0.0, hy, hx-2.9*U, hy-sg*o*U-0.1*U], fill=(190,196,210), width=lw+1)
        for sg in (-1, 1): d.ellipse([hx-1.9*U-0.3*U*0+0.05*U, hy+sg*0.2*U-0.15*U, hx-1.9*U+0.35*U, hy+sg*0.2*U+0.15*U], outline=(240,90,90), width=lw)
    if mirror and not dark:
        mx, my = x-1.15*U, y-1.0*U
        d.line([mx, my+0.4*U, mx+0.2*U, my+1.0*U], fill=(240,120,170), width=lw+2)
        ell(d, mx-0.4*U, my-0.5*U, mx+0.4*U, my+0.45*U, (200,236,250), max(2, lw//2))
        d.line([mx-0.15*U, my-0.25*U, mx+0.05*U, my-0.35*U], fill=(255,255,255), width=max(2, lw//2))
def draw_head(d, x, y, U, eyes='shut', style=None, t=0.0, grow=1.0):
    # (x, y) = center of head
    lw = max(3, int(U*0.06)); hy0 = y-0.5*U
    rr(d, x-0.5*U, hy0, x+0.5*U, y+0.45*U, 0.26*U, SKIN, lw)
    rr(d, x-0.55*U, hy0-0.1*U, x+0.55*U, hy0+0.3*U, 0.2*U, HAIRC, lw, shade=False, gloss=False)
    ey = y-0.02*U
    for sg in (-1, 1):
        cx = x+sg*0.2*U; op = eyes == 'wide' or eyes == 'happy' or (eyes == 'peek' and sg > 0 and (t % 2.0) > 0.3)
        if eyes == 'happy': d.arc([cx-0.1*U, ey-0.09*U, cx+0.1*U, ey+0.12*U], 200, 340, fill=K, width=lw)
        elif eyes == 'wide':
            d.ellipse([cx-0.17*U, ey-0.2*U, cx+0.17*U, ey+0.2*U], fill=(255,255,255), outline=OL, width=max(2, lw//2)); d.ellipse([cx-0.06*U, ey-0.07*U, cx+0.06*U, ey+0.08*U], fill=K)
        elif op: d.ellipse([cx-0.07*U, ey-0.11*U, cx+0.07*U, ey+0.11*U], fill=K); d.ellipse([cx-0.04*U, ey-0.08*U, cx, ey-0.03*U], fill=(255,255,255))
        else: d.arc([cx-0.1*U, ey-0.12*U, cx+0.1*U, ey+0.06*U], 20, 160, fill=K, width=lw)
        d.ellipse([x+sg*0.34*U-0.1*U, ey+0.17*U, x+sg*0.34*U+0.1*U, ey+0.28*U], fill=(244,150,150))
    if eyes == 'wide': d.ellipse([x-0.1*U, ey+0.2*U, x+0.1*U, ey+0.44*U], fill=(78,24,46))
    elif eyes == 'happy': d.pieslice([x-0.18*U, ey+0.08*U, x+0.18*U, ey+0.4*U], 0, 180, fill=(88,26,48))
    else: d.arc([x-0.12*U, ey+0.2*U, x+0.12*U, ey+0.34*U], 20, 160, fill=K, width=lw)
    if style: draw_hairdo(d, x, hy0+0.05*U, U, style, t=t, grow=grow)
def draw_bed(d, x, y, U, blanket=(110,150,240), part='back'):
    lw = max(3, int(U*0.06))
    if part == 'back':
        rr(d, x-2.4*U, y-3.6*U, x+2.4*U, y-0.4*U, 0.4*U, (170,110,70), lw)
        rr(d, x-1.4*U, y-3.0*U, x+1.4*U, y-1.9*U, 0.4*U, (250,250,255), lw, shade=False)
    else:
        rr(d, x-2.6*U, y-1.9*U, x+2.6*U, y-0.2*U, 0.3*U, blanket, lw)
        for k in range(4): d.line([x-2.4*U+k*1.6*U, y-1.85*U, x-2.0*U+k*1.6*U, y-0.25*U], fill=lit(blanket, 1.2), width=max(2, lw))
        rr(d, x-2.6*U, y-1.95*U, x+2.6*U, y-1.55*U, 0.15*U, (250,250,255), lw, shade=False, gloss=False)
        for sg in (-1, 1): rr(d, x+sg*2.5*U-0.18*U, y-0.4*U, x+sg*2.5*U+0.18*U, y+0.15*U, 0.05*U, (150,96,60), lw, shade=False, gloss=False)
def draw_room(d, x, y, U, night=True, lamp=0.0):
    wall = lerpc((250,214,200), (70,70,130), 1.0 if night else 0.0); wall = lerpc(wall, (240,190,150), lamp*0.6)
    d.rectangle([x-14*U, y-14*U, x+14*U, y], fill=wall)
    for k in range(-14, 15): d.line([x+k*U, y-14*U, x+k*U, y], fill=shd(wall, 0.94), width=max(2, int(U*0.25)))
    d.rectangle([x-14*U, y-1.0*U, x+14*U, y], fill=shd(wall, 0.8))
    lw = max(3, int(U*0.06)); wx, wy = x+3.8*U, y-7.6*U
    rr(d, wx-1.7*U, wy-1.7*U, wx+1.7*U, wy+1.7*U, 0.15*U, (30,34,80) if night else (170,220,255), lw, shade=False, gloss=False)
    if night: d.ellipse([wx-0.5*U, wy-1.0*U, wx+0.3*U, wy-0.2*U], fill=(250,246,220))
    else: d.ellipse([wx-0.6*U, wy-1.1*U, wx+0.4*U, wy-0.1*U], fill=(255,236,120))
    d.line([wx, wy-1.7*U, wx, wy+1.7*U], fill=OL, width=lw); d.line([wx-1.7*U, wy, wx+1.7*U, wy], fill=OL, width=lw)
    px, py = x-4.2*U, y-7.6*U
    rr(d, px-1.2*U, py-1.5*U, px+1.2*U, py+1.5*U, 0.1*U, (255,240,200) if not night else (120,110,150), lw, shade=False, gloss=False)
    star4(d, px, py-0.2*U, 0.3*U, (250,190,60) if not night else (150,130,90))
def draw_camera(d, x, y, U, flash=0.0):
    lw = max(3, int(U*0.06))
    for sg in (-1, 0, 1): d.line([x, y-3.0*U, x+sg*0.9*U, y], fill=OL, width=lw+2)
    rr(d, x-1.0*U, y-4.3*U, x+1.0*U, y-2.9*U, 0.15*U, (60,60,80), lw)
    ell(d, x-0.5*U, y-4.1*U, x+0.5*U, y-3.1*U, (40,44,70), lw); d.ellipse([x-0.25*U, y-3.85*U, x+0.0*U, y-3.6*U], fill=(160,200,255))
    rr(d, x-0.4*U, y-4.8*U, x+0.4*U, y-4.3*U, 0.05*U, (255,250,220) if flash > 0.1 else (200,200,210), lw, shade=False, gloss=False)
def draw_backdrop(d, x, y, U):
    d.rectangle([x-5*U, y-9*U, x+5*U, y], fill=(120,170,230)); d.ellipse([x-3*U, y-7*U, x+3*U, y-1*U], fill=(150,195,245))
def draw_salon(d, x, y, U):
    lw = max(3, int(U*0.06))
    rr(d, x-1.6*U, y-2.2*U, x+1.6*U, y, 0.15*U, (250,200,220), lw)
    rr(d, x-0.4*U, y-1.4*U, x+0.4*U, y, 0.1*U, (150,100,70), lw, shade=False, gloss=False)
    for k in range(5): d.polygon([(x-1.8*U+k*0.72*U, y-2.2*U), (x-1.08*U+k*0.72*U, y-2.2*U), (x-1.44*U+k*0.72*U, y-1.8*U)], fill=(240,90,140) if k % 2 == 0 else (255,255,255), outline=OL)
    nametag(d, x, y-2.85*U, U*0.9, "SPIKY SALON", (255,246,214))
_hairdo = _fn(draw_hairdo); _porc = _fn(draw_porc); _head = _fn(draw_head); _bed = _fn(draw_bed); _room = _fn(draw_room); _cam = _fn(draw_camera); _bd = _fn(draw_backdrop); _salon = _fn(draw_salon); _stree = _fn(draw_sumtree)
def _house(d, x, y, k, **kw): draw_house(d, x, y, k, **kw)
def _lamp(d, x, y, k): draw_lamp(d, x, y, k)

def hairkid(S, pos, t, s, style, grow=1.0, **kw):
    kid(S, pos, t, s, **kw)
    S.add((pos[0], pos[1]+3.05*s-0.05, pos[2]+0.04), _hairdo, s=s, style=style, t=t, grow=grow)
def room(S, night=True, lamp=0.0):
    S.ground(lambda cx, cz, par: ((170,120,90) if par else (160,112,84)) if not night else ((90,70,90) if par else (84,66,86)), size=2.0, n=10)
    S.add((0, 0, -5), _room, night=night, lamp=lamp)
def mk(cam, tgt, t, night=True, lamp=0.0, flash=0.0):
    if not night: return Scene(cam, tgt, t, amb=(255,250,240), haze=(250,220,200), rain=0.0, flash=flash)
    return Scene(cam, tgt, t, amb=lerpc((170,176,236), (255,220,180), lamp), haze=(40,40,80), rain=0.0)
BED = (0.0, 0, -2.6)
def bedscene(S, t, eyes, style=None, porc=None, lamp=0.0, grow=1.0):
    S.add(BED, _bed, s=1.25, part='back')
    S.add((BED[0]-0.2, 3.05, BED[2]+0.3), _head, s=1.25, eyes=eyes, style=style, t=t, grow=grow)
    S.add((BED[0], 0, BED[2]+1.2), _bed, s=1.25, part='front')
    if porc: S.add((BED[0]+1.4, 1.9*1.25, BED[2]+0.6), _porc, s=0.95, t=t, **porc)

def build(si, t, p):
    T = START[si]+t
    if si == 0:
        S = mk((lerp(-0.4, 0.4, p), 3.2, lerp(8.5, 7.6, ease(p))), (0, 3.4, -2), t, night=False); room(S, night=False)
        g = 0.45+0.55*ease(min(1, t/0.45)); st = 'tower' if t < 2.2 else 'pineapple'; g = g if t < 2.2 else ease(min(1, (t-2.2)/0.3))
        hairkid(S, (0, 0, 0.5), t, 1.4, st, grow=g, anim='flail', mood='shock', phase=0.3, **SKY)
        if t < 0.7 or 2.2 < t < 2.9: sparkle(S, (0, 5.2, 0.6), ((t if t < 2.2 else t-2.2))*1.4, col=(255,240,200))
        S.add((2.6, 6.8, 0.8), _big, text="POP!" if t < 2.2 else "AGAIN?!", s=0.5, col=(255,236,140))
        return S, gradient((250,214,200), (240,200,190)), 'sum'
    if si == 1:
        fl = flash_curve(t, [(1.4, 1.0)])
        S = mk((0, 3.0, 9.0), (0, 3.2, -1), t, night=False, flash=fl)
        S.ground(lambda cx, cz, par: (200,200,214) if par else (190,190,206), size=2.0, n=10)
        S.add((0, 0, -3.5), _bd)
        hairkid(S, (0, 0, -2.0), t, 1.25, 'pineapple', anim='hands' if t < 1.4 else 'idle', mood='joy' if t < 1.4 else 'shock', phase=0.3, **SKY)
        S.add((2.6, 0, 2.4), _cam, s=0.8, flash=fl)
        S.add((-2.6, 7.6, -1.5), _big, text="SAY CHEESE!", s=0.42, col=(255,236,140))
        return S, gradient((200,200,214), (180,180,200)), 'sum'
    if si in (2, 3, 4, 5):
        lamp = ease(min(1, t/0.3)) if si == 5 else 0.0
        S = mk((lerp(0, 0.5, p), 3.0, lerp(8.0, 7.0, ease(p))) if si != 5 else (0.4, 3.0, 6.6), (0.3, 2.6, -2.6), t, lamp=lamp); room(S, lamp=lamp)
        eyes = {2: 'peek', 3: 'peek', 4: 'wide', 5: 'wide'}[si]
        porc = None
        if si == 4:
            cl = ease(min(1, t/1.4)); porc = dict(dark=True, hop=0.2 if cl < 1 else 0.0)
            S.add((BED[0]+lerp(3.6, 1.4, cl), lerp(0.0, 1.9*1.25, cl), BED[2]+0.6), _porc, s=0.95, t=t, **porc); porc = None
        if si == 5: porc = dict(mood='happy', comb=True)
        bedscene(S, t, eyes, porc=porc)
        if si == 3:
            for k, tt in enumerate((0.5, 1.2, 1.9)):
                if t > tt: S.add((-3.0+k*1.6, 6.2+k*0.5, -2.0), _big, text="SNIP!", s=0.42, col=(255,236,140))
        if si == 5:
            S.glow((-3.5, 4.0, -2.4), 6.0, (255,220,150), 0.7*lamp)
            if t > 0.3: sparkle(S, (1.4, 3.6, -1.8), (t-0.3)*0.8, col=(255,236,180))
        return S, gradient((30,30,70), (60,50,90)), 'night' if si != 5 else 'warmin'
    if si == 6:
        S = mk((0.2, 2.6, lerp(6.0, 5.4, ease(p))), (0, 1.6, -2.0), t, lamp=1.0); room(S, lamp=1.0)
        S.add(BED, _bed, s=1.25, part='back'); S.add((BED[0], 0, BED[2]+1.2), _bed, s=1.25, part='front')
        sad = t > 1.8
        S.add((0.4, 1.9*1.25, -1.1), _porc, s=1.15, t=t, mood='sad' if sad else 'happy', comb=not sad, mirror=sad)
        if not sad: S.add((-1.6, 5.6, -1.0), _big, text="?", s=0.6, col=(255,236,140)); S.add((-1.8, 3.8, -1.2), _hairdo, s=1.0, style='tower', t=t)
        S.glow((-3.5, 4.0, -2.4), 6.0, (255,220,150), 0.6)
        return S, gradient((30,30,70), (60,50,90)), 'warmin'
    if si == 7:
        S = Scene((lerp(-1.5, 1.5, p), 2.8, 8.5), (lerp(-1.5, 1.5, p), 2.6, -2), t, amb=(176,184,236), haze=(50,56,104), rain=0.0)
        S.hills([(-100, (40,44,90), 18, 1)])
        S.ground(lambda cx, cz, par: (120,116,140) if -1.5 < cz < 1.5 else ((70,96,80) if par else (66,90,76)), size=2.0, n=24)
        for i, x in enumerate((-16, -7, 2, 11, 20)):
            S.add((x, 0, -8), _house, w=6, h=4.2, wall=[(250,200,170), (190,210,250), (250,230,160), (200,236,200), (230,200,250)][i], roof=(90,80,120), warm=True)
            for sg in (-1, 1): S.glow((x+sg*1.9, 2.6, -7.5), 2.6, (255,200,110), 0.7)
        for x in (-11, 6.5): S.add((x, 0, -3.0), _lamp); S.glow((x, 4.8, -3.0), 3.0, (255,220,150), 0.8)
        px = lerp(-3.5, 3.5, p); S.shadow((px, 0, 0.5), 0.9); S.add((px, 0, 0.5), _porc, s=1.3, t=t, mood='happy', comb=True, hop=0.25)
        for k in range(5): S.add((px-1.2-k*0.8, 1.0+0.3*math.sin(t*6+k), 0.5), _star, r=0.1, col=(255,240,180))
        night = night_sky_simple(T)
        return S, night, 'night'
    if si == 8:
        S = mk((0.3, 3.2, lerp(7.0, 6.2, ease(p))), (0, 3.0, -2.6), t, lamp=1.0); room(S, lamp=1.0)
        S.add(BED, _bed, s=1.25, part='back')
        st = 'rainbow' if t > 1.5 else None; g = ease(min(1, max(0, (t-1.5)/0.4)))
        kid(S, (0, 0.8, -2.0), t, 1.25, anim='cheer' if t > 1.5 else 'point', mood='joy' if t > 1.5 else 'smug', phase=0.3, shadow=False, **SKY)
        if st: S.add((0, 0.8+3.05*1.25-0.05, -1.96), _hairdo, s=1.25, style=st, t=t, grow=g)
        S.add((BED[0], 0, BED[2]+1.2), _bed, s=1.25, part='front')
        S.add((1.9, 1.9*1.25, -1.2), _porc, s=0.9, t=t, mood='happy', comb=True, scissors=t < 1.5)
        if t > 1.5: sparkle(S, (0, 5.6, -1.8), (t-1.5)*0.9, col=(255,240,200)); S.add((-2.2, 7.2, -1.8), _big, text="TA-DA!", s=0.5, col=(255,236,140))
        S.glow((-3.5, 4.0, -2.4), 6.0, (255,220,150), 0.6)
        return S, gradient((30,30,70), (60,50,90)), 'warmin'
    if si == 9:
        S = Scene((lerp(-1, 1, p), 3.2, 12.5), (0, 3.2, -2), t, amb=(255,250,240), haze=(200,230,250), rain=0.0)
        S.hills([(-100, (150,200,150), 20, 1), (-80, (120,190,130), 12, 2)])
        S.ground(lambda cx, cz, par: (214,210,204) if -1.5 < cz < 1.5 else ((120,200,96) if par else (112,190,90)), size=2.0, n=24)
        for i, x in enumerate((-16, -7, 11, 20)): S.add((x, 0, -9), _house, w=6, h=4.2, wall=[(250,200,170), (190,210,250), (200,236,200), (230,200,250)][i], roof=[(190,90,80), (90,110,190), (80,150,100), (150,100,190)][i], warm=False)
        S.add((-1.0, 0, -4.5), _salon, s=1.3)
        for j, (x, st, sh) in enumerate(((-6.4, 'spikes', (120,200,120)), (-4.0, 'puffs', (150,120,230)), (5.8, 'long', (250,170,70)))):
            hairkid(S, (x, 0, 1.0+(j % 2)*0.6), t, 1.0, st, anim='cheer', mood='joy', phase=j*1.3, shirt=sh, hat=None, hair=HAIRC)
        hairkid(S, (2.2, 0, 2.2), t, 1.1, 'rainbow', anim='wave', mood='joy', phase=0.3, **SKY)
        S.add((-1.0, 0, -2.6), _porc, s=0.9, t=t, mood='happy', comb=True)
        return S, summer_sky(T), 'sum'
    S = mk((0, 3.2, lerp(8.0, 7.2, ease(p))), (0.3, 3.6, -1), t, night=False); room(S, night=False)
    hairkid(S, (-0.9, 0, 0.2), t, 1.3, 'rainbow', anim='hands', mood='joy', phase=0.3, **SKY)
    S.add((1.9, 0, 0.6), _porc, s=1.1, t=t, mood='happy', comb=True, hop=0.15)
    return S, gradient((250,214,200), (240,200,190)), 'sum'

def night_sky_simple(t):
    img = gradient((18,22,64), (70,64,130)).copy(); d = ImageDraw.Draw(img); rng = np.random.default_rng(8)
    for i in range(130):
        x = rng.uniform(0, RW); y = rng.uniform(0, RH*0.6); r = rng.uniform(1.2, 3.0)
        d.ellipse([x-r, y-r, x+r, y+r], fill=(255,252,230))
    d.ellipse([705, 245, 875, 415], fill=(252,248,226))
    return img
def frame(si, t, p): return frame_generic(__import__(__name__), si, t, p)
def ending(img, t):
    chips(img, t, [("Rainbow", (255,190,210)), ("Pineapple", (250,230,140)), ("Mohawk", (200,240,180)), ("Bunny ears", (240,220,240)), ("Super long", (255,210,150)), ("Spikes!", (170,220,255))])
TESTPTS = [(0, 0.0), (0, 1.0), (0, 3.0), (1, 1.0), (2, 1.2), (3, 2.2), (4, 2.0), (5, 1.4), (6, 2.8), (7, 1.4), (8, 2.4), (9, 2.0), (10, 2.4)]

def audio():
    A = Audio(__import__(__name__)); S_ = START; tot = A.total
    sc = [659.3, 784, 880, 987.8, 1174.7, 1318.5]
    groove(A, 0, S_[2], sc, [82.4, 110, 98, 123.5], 112, [[0,-1,2,-1,4,-1,3,-1,2,-1,1,-1,0,-1,2,-1]], v=0.08)
    for q in (0.05, 2.2): pop(A, q, 0.4); riser(A, max(0, q-0.3), 0.3, 0.2)
    k = ar(0.3); A.put(A.sfx, hp(A.rng.standard_normal(len(k)), 3000)*np.exp(-k*25)*0.5, S_[1]+1.4)
    for i, ts in enumerate(np.arange(S_[2], S_[5], 0.6)): A.put(A.mus, bell([659.3, 587.3, 523.3, 493.9][i % 4], 0.9, 0.035), ts)
    tension(A, S_[3], S_[5]+0.2, 77.8, 0.12)
    for tt in (0.5, 1.2, 1.9):
        for q in (0, 0.07):
            k = ar(0.06); A.put(A.sfx, hp(A.rng.standard_normal(len(k)), 4000)*np.exp(-k*60)*0.5, S_[3]+tt+q)
    for q in range(5): k = ar(0.08); A.put(A.sfx, hp(A.rng.standard_normal(len(k)), 2500)*np.exp(-k*40)*0.25, S_[4]+0.2+q*0.28)
    for j, f in enumerate((784, 988, 1175, 1568)): ding(A, S_[5]+0.1+j*0.08, f, 0.16)
    for i, f in enumerate((440, 415, 392, 370)): A.put(A.mus, pluck(f, 0.9, 0.08), S_[6]+1.8+i*0.45)
    groove(A, S_[7], tot, [523.3, 587.3, 659.3, 784, 880, 1046.5], [65.4, 87.3, 98, 65.4], 120,
           [[0,-1,2,-1,3,-1,4,-1,5,-1,4,-1,3,-1,2,-1], [3,-1,4,-1,5,-1,4,-1,3,-1,2,-1,0,-1,2,-1]], v=0.11)
    for j, f in enumerate((1175, 1568, 1976)): ding(A, S_[8]+1.5+j*0.12, f, 0.2)
    cheer(A, S_[9]+0.2, 2.2)
    finish_audio(A, f"{V3}/hair_mix.wav")

if __name__ == "__main__": main(__import__(__name__))
