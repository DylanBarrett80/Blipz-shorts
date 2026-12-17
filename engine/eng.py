import math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops, ImageEnhance

RW, RH = 1080, 1920
OW, OH = 720, 1280
FPS = 30
import os
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Inter-BlackItalic.otf")
_fc = {}
def F(sz):
    sz = max(8, int(sz))
    if sz not in _fc: _fc[sz] = ImageFont.truetype(FONT, sz)
    return _fc[sz]
OL = (40, 30, 56); SKIN = (250, 214, 150); K = (32, 24, 40)

def ease(x): x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, t): return a + (b - a) * t
def lerpc(a, b, t): return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))
def shd(c, k=0.74): return (int(c[0]*k*0.96), int(c[1]*k*0.99), int(min(255, c[2]*k*1.12)))
def lit(c, k=1.16): return tuple(min(255, int(v*k)) for v in c)

# ---------------- primitives ----------------
def rr(d, x0, y0, x1, y1, r, fill, lw, shade=True, gloss=True):
    d.rounded_rectangle([x0-lw, y0-lw, x1+lw, y1+lw], r+lw, fill=OL)
    d.rounded_rectangle([x0, y0, x1, y1], r, fill=fill)
    w = x1-x0; h = y1-y0
    if shade and w > 6:
        d.rounded_rectangle([x0+w*0.66, y0, x1, y1], r, fill=shd(fill), corners=(False, True, True, False))
    if gloss and w > 10 and h > 10:
        d.rounded_rectangle([x0+w*0.1, y0+h*0.12, x0+w*0.2, y0+h*0.45], max(1, w*0.04), fill=lit(fill, 1.25))
def ell(d, x0, y0, x1, y1, fill, lw):
    d.ellipse([x0-lw, y0-lw, x1+lw, y1+lw], fill=OL); d.ellipse([x0, y0, x1, y1], fill=fill)
def poly(d, pts, fill, lw):
    d.polygon(pts, fill=fill); d.line(pts+[pts[0]], fill=OL, width=lw, joint="curve")
def capsule(d, x, y, L, w, a, fill, lw):
    dx, dy = math.sin(a), math.cos(a); px, py = math.cos(a), -math.sin(a)
    x2, y2 = x+dx*L, y+dy*L; h = w/2
    for pad, col in ((lw, OL), (0, fill)):
        hh = h+pad
        d.polygon([(x+px*hh, y+py*hh), (x2+px*hh, y2+py*hh), (x2-px*hh, y2-py*hh), (x-px*hh, y-py*hh)], fill=col)
        d.ellipse([x-hh, y-hh, x+hh, y+hh], fill=col); d.ellipse([x2-hh, y2-hh, x2+hh, y2+hh], fill=col)
    return x2, y2
def heart(d, x, y, s, col):
    d.ellipse([x-s, y-s, x, y], fill=col); d.ellipse([x, y-s, x+s, y], fill=col)
    d.polygon([(x-s, y-s*0.35), (x+s, y-s*0.35), (x, y+s*1.1)], fill=col)
def star4(d, x, y, r, col):
    d.polygon([(x, y-r*2), (x+r*0.5, y-r*0.5), (x+r*2, y), (x+r*0.5, y+r*0.5), (x, y+r*2), (x-r*0.5, y+r*0.5), (x-r*2, y), (x-r*0.5, y-r*0.5)], fill=col)

# ---------------- characters ----------------
def arm_angles(anim, t, phase, fx):
    s = math.sin(t*9+phase)
    if anim == 'cheer': return -(2.5+0.3*s), 2.5+0.3*s
    if anim == 'wave': return -0.12, 2.4+0.45*s
    if anim == 'point': return (-0.12, 1.45) if fx > 0 else (-1.45, 0.12)
    if anim == 'reach': return (-0.12, 1.55) if fx > 0 else (-1.55, 0.12)
    if anim == 'flail': return -(2.2+0.6*math.sin(t*16+phase)), 2.2+0.6*math.sin(t*16+phase+1.5)
    if anim == 'lift': return -2.9, 2.9
    if anim == 'hands': return -1.35, 1.35
    if anim == 'walk':
        w = math.sin(t*8+phase); return -0.1+w*0.5, 0.1-w*0.5
    if anim == 'run':
        w = math.sin(t*16+phase); return -0.2+w*0.9, 0.2-w*0.9
    if anim == 'sad': return -0.05, 0.05
    return -(0.12+0.04*math.sin(t*3+phase)), 0.12+0.04*math.sin(t*3+phase+1)

def draw_char(d, x, y, U, shirt=(60,150,230), pants=(45,60,110), anim='idle', mood='happy', t=0.0, phase=0.0,
              hat=None, hatcol=(220,60,70), hair=(70,45,30), back=False, fx=1, look=0.0, skin=SKIN):
    lw = max(3, int(U*0.06)); sw = 0.0; jump = 0.0
    if anim == 'cheer': jump = abs(math.sin(t*5+phase))*0.4
    if anim == 'walk': sw = math.sin(t*8+phase); jump = abs(sw)*0.08
    if anim == 'run': sw = math.sin(t*16+phase); jump = abs(sw)*0.18
    y = y-jump*U; hipy = y-1.0*U
    for sg in (-1, 1):
        lift = max(0.0, sw*sg)*(0.28 if anim == 'walk' else 0.45) if anim in ('walk', 'run') else 0.0
        if anim == 'flail': lift = max(0.0, math.sin(t*14+sg))*0.3
        lx = x+sg*0.27*U; L = (0.8-lift)*U
        capsule(d, lx, hipy, L, 0.46*U, 0, pants, lw)
        sy = hipy+L
        rr(d, lx-0.34*U, sy-0.13*U, lx+0.34*U, sy+0.23*U, 0.13*U, (52,46,70), lw, shade=False, gloss=False)
    rr(d, x-0.62*U, y-2.05*U, x+0.62*U, y-0.95*U, 0.2*U, shirt, lw)
    d.rectangle([x-0.62*U+lw, y-1.72*U, x+0.62*U-lw, y-1.5*U], fill=lit(shirt, 1.2))
    d.rectangle([x-0.62*U+lw, y-1.12*U, x+0.62*U-lw, y-0.97*U], fill=(70,52,48))
    aL, aR = arm_angles(anim, t, phase, fx)
    hands = []
    for sg, a in ((-1, aL), (1, aR)):
        sx = x+sg*0.76*U; sy_ = y-1.9*U
        hx, hy = capsule(d, sx, sy_, 1.0*U, 0.46*U, a, skin, lw)
        capsule(d, sx, sy_, 0.5*U, 0.5*U, a, shirt, lw)
        hands.append((hx, hy))
    hcy = y-2.55*U; hy0 = hcy-0.5*U; hy1 = hcy+0.45*U
    if back:
        rr(d, x-0.52*U, hy0, x+0.52*U, hy1, 0.26*U, hair, lw)
    else:
        rr(d, x-0.5*U, hy0, x+0.5*U, hy1, 0.26*U, skin, lw)
        ex = 0.2*U; ey = hcy-0.02*U; lk = look*0.05*U
        blink = ((t*0.7+phase*0.37) % 2.5) < 0.12
        if mood in ('happy', 'smug'):
            for sg in (-1, 1):
                cx = x+sg*ex+lk
                if blink or mood == 'smug': d.line([cx-0.1*U, ey, cx+0.1*U, ey+(0.03*U if mood == 'smug' else 0)], fill=K, width=lw)
                else:
                    d.ellipse([cx-0.075*U, ey-0.13*U, cx+0.075*U, ey+0.13*U], fill=K)
                    d.ellipse([cx-0.04*U, ey-0.1*U, cx+0.01*U, ey-0.04*U], fill=(255,255,255))
                d.ellipse([x+sg*0.34*U-0.1*U, ey+0.17*U, x+sg*0.34*U+0.1*U, ey+0.28*U], fill=(244,150,150))
            if mood == 'smug':
                d.line([x-0.18*U, ey+0.27*U, x+0.05*U, ey+0.27*U, x+0.2*U, ey+0.18*U], fill=K, width=lw)
                for sg in (-1, 1): d.line([x+sg*ex-0.14*U, ey-0.24*U+(0.05*U if sg < 0 else 0), x+sg*ex+0.14*U, ey-0.24*U+(0.05*U if sg > 0 else 0)], fill=K, width=lw)
            else:
                d.arc([x-0.2*U, ey+0.08*U, x+0.2*U, ey+0.36*U], 20, 160, fill=K, width=lw)
        elif mood in ('scared', 'shock'):
            big = 0.17 if mood == 'scared' else 0.2
            for sg in (-1, 1):
                cx = x+sg*ex+lk
                d.ellipse([cx-big*U, ey-big*1.15*U, cx+big*U, ey+big*1.15*U], fill=(255,255,255), outline=OL, width=max(2, lw//2))
                d.ellipse([cx-0.06*U+lk, ey-0.07*U, cx+0.06*U+lk, ey+0.08*U], fill=K)
                d.line([cx-0.17*U, ey-0.3*U-sg*0.04*U, cx+0.17*U, ey-0.3*U+sg*0.04*U], fill=K, width=lw)
            mw = 0.1 if mood == 'scared' else 0.14
            d.ellipse([x-mw*U, ey+0.2*U, x+mw*U, ey+0.2*U+mw*2.3*U], fill=(78,24,46), outline=OL, width=max(2, lw//2))
            if mood == 'scared':
                q = (t*0.8) % 1; sxx = x+0.48*U; syy = hy0+0.1*U+q*0.3*U
                d.polygon([(sxx, syy-0.14*U), (sxx-0.08*U, syy+0.04*U), (sxx+0.08*U, syy+0.04*U)], fill=(130,205,255))
                d.ellipse([sxx-0.08*U, syy-0.02*U, sxx+0.08*U, syy+0.12*U], fill=(130,205,255))
        elif mood == 'joy':
            for sg in (-1, 1):
                cx = x+sg*ex
                d.arc([cx-0.12*U, ey-0.12*U, cx+0.12*U, ey+0.14*U], 200, 340, fill=K, width=lw+1)
                d.ellipse([x+sg*0.34*U-0.1*U, ey+0.17*U, x+sg*0.34*U+0.1*U, ey+0.28*U], fill=(244,150,150))
            d.pieslice([x-0.22*U, ey+0.02*U, x+0.22*U, ey+0.46*U], 0, 180, fill=(88,26,48), outline=OL, width=max(2, lw//2))
            d.pieslice([x-0.12*U, ey+0.22*U, x+0.12*U, ey+0.46*U], 0, 180, fill=(238,104,124))
        elif mood == 'sad':
            for sg in (-1, 1):
                cx = x+sg*ex
                d.ellipse([cx-0.07*U, ey-0.08*U, cx+0.07*U, ey+0.14*U], fill=K)
                d.line([cx-0.15*U, ey-0.2*U+sg*0.06*U, cx+0.15*U, ey-0.2*U-sg*0.06*U], fill=K, width=lw)
            d.arc([x-0.16*U, ey+0.28*U, x+0.16*U, ey+0.5*U], 200, 340, fill=K, width=lw)
        elif mood == 'focus':
            for sg in (-1, 1):
                cx = x+sg*ex
                d.ellipse([cx-0.08*U, ey-0.09*U, cx+0.08*U, ey+0.12*U], fill=K)
                d.ellipse([cx-0.04*U, ey-0.06*U, cx, ey-0.01*U], fill=(255,255,255))
                d.line([cx-0.17*U, ey-0.2*U-sg*0.06*U, cx+0.17*U, ey-0.2*U+sg*0.06*U], fill=K, width=lw+1)
            d.line([x-0.12*U, ey+0.3*U, x+0.12*U, ey+0.3*U], fill=K, width=lw)
        else:  # calm
            for sg in (-1, 1): d.line([x+sg*ex-0.1*U, ey, x+sg*ex+0.1*U, ey+0.02*U], fill=K, width=lw)
            d.line([x-0.12*U, ey+0.26*U, x+0.12*U, ey+0.26*U], fill=K, width=lw)
    # hair / hats
    if hat == 'beanie':
        rr(d, x-0.58*U, hy0-0.22*U, x+0.58*U, hy0+0.26*U, 0.24*U, hatcol, lw, shade=True, gloss=False)
        rr(d, x-0.62*U, hy0+0.1*U, x+0.62*U, hy0+0.34*U, 0.1*U, lit(hatcol, 1.25), lw, shade=False, gloss=False)
        ell(d, x-0.2*U, hy0-0.62*U, x+0.2*U, hy0-0.22*U, (255,255,255), lw)
    elif hat == 'cap':
        rr(d, x-0.56*U, hy0-0.18*U, x+0.56*U, hy0+0.24*U, 0.22*U, hatcol, lw, shade=True, gloss=False)
        rr(d, x+(0.1 if fx > 0 else -0.95)*U, hy0+0.1*U, x+(0.95 if fx > 0 else -0.1)*U, hy0+0.3*U, 0.08*U, shd(hatcol, 0.85), lw, shade=False, gloss=False)
    elif not back:
        rr(d, x-0.55*U, hy0-0.1*U, x+0.55*U, hy0+0.3*U, 0.2*U, hair, lw, shade=False, gloss=False)
        d.polygon([(x-0.5*U, hy0+0.25*U), (x-0.1*U, hy0+0.34*U), (x-0.34*U, hy0+0.1*U)], fill=hair)
        d.polygon([(x+0.5*U, hy0+0.25*U), (x+0.1*U, hy0+0.34*U), (x+0.34*U, hy0+0.1*U)], fill=hair)
    return hands

def nametag(d, x, y, U, text="MAY", col=(255,246,214), tcol=(70,40,50)):
    f = F(0.42*U); w = d.textlength(text, font=f)+0.5*U; h = 0.62*U; lw = max(2, int(U*0.04))
    d.rounded_rectangle([x-w/2-lw, y-h/2-lw, x+w/2+lw, y+h/2+lw], 0.2*U, fill=OL)
    d.rounded_rectangle([x-w/2, y-h/2, x+w/2, y+h/2], 0.18*U, fill=col)
    d.text((x, y), text, font=f, fill=tcol, anchor="mm")

# ---------------- props ----------------
def draw_house(d, x, y, U, w=6, h=4.2, wall=(225,95,85), roof=(130,60,55), warm=True):
    lw = max(3, int(U*0.05))
    rr(d, x-w/2*U, y-h*U, x+w/2*U, y, 0.15*U, wall, lw)
    top = y-(h+w*0.42)*U
    poly(d, [(x-(w/2+0.55)*U, y-h*U), (x, top), (x+(w/2+0.55)*U, y-h*U)], roof, lw)
    d.polygon([(x, top), (x+(w/2+0.55)*U, y-h*U), (x, y-h*U)], fill=shd(roof))
    rr(d, x-0.4*U, y-1.8*U, x+0.4*U, y, 0.2*U, (104,64,42), lw, shade=False, gloss=False)
    wc = (255,214,128) if warm else (176,224,252)
    for sg in (-1, 1): rr(d, x+sg*1.9*U-0.5*U, y-3.1*U, x+sg*1.9*U+0.5*U, y-2.0*U, 0.12*U, wc, lw, shade=False, gloss=False)
def draw_tree(d, x, y, U, t=0.0, s=1.0):
    lw = max(3, int(U*0.05)); sw = math.sin(t*2.0+x*0.02)*0.3*U*s
    capsule(d, x, y, 2.8*U*s, 0.6*U*s, math.pi-sw/(U*s*3), (88,62,44), lw)
    cx = x+sw*0.9
    for ox, oy, r, c in ((-0.9, -3.4, 1.2, (40,98,70)), (0.9, -3.4, 1.2, (34,88,62)), (0, -4.4, 1.4, (48,110,78))):
        ell(d, cx+(ox-r)*U*s, y+(oy-r)*U*s, cx+(ox+r)*U*s, y+(oy+r)*U*s, c, lw)
def draw_lamp(d, x, y, U):
    lw = max(2, int(U*0.05))
    rr(d, x-0.12*U, y-4.4*U, x+0.12*U, y, 0.05*U, (60,60,80), lw, shade=False, gloss=False)
    rr(d, x-0.4*U, y-5.2*U, x+0.4*U, y-4.4*U, 0.2*U, (255,236,160), lw, shade=False)
def draw_fence(d, x, y, U, L=5.0):
    lw = max(2, int(U*0.04)); n = int(L/0.6)
    for i in range(n+1):
        px = x-L/2*U+i*L*U/n
        d.polygon([(px-0.12*U, y), (px+0.12*U, y), (px+0.12*U, y-1.1*U), (px, y-1.3*U), (px-0.12*U, y-1.1*U)], fill=(236,232,226), outline=OL)
    d.rectangle([x-L/2*U, y-0.85*U, x+L/2*U, y-0.7*U], fill=(220,214,206), outline=OL, width=max(1, lw//2))
def draw_boulder(d, x, y, U):
    lw = max(3, int(U*0.05))
    pts = [(x-1.3*U, y), (x-1.25*U, y-1.1*U), (x-0.6*U, y-1.9*U), (x+0.4*U, y-2.0*U), (x+1.2*U, y-1.3*U), (x+1.3*U, y)]
    poly(d, pts, (140,138,152), lw)
    d.polygon([(x+0.4*U, y-2.0*U), (x+1.2*U, y-1.3*U), (x+1.3*U, y), (x+0.3*U, y)], fill=(112,110,128))
    d.ellipse([x-0.7*U, y-1.5*U, x-0.3*U, y-1.2*U], fill=(170,168,182))
def draw_zap(d, x, y, U, t=0.0):
    rng = np.random.default_rng(int(t*24) % 97)
    for j in range(4):
        pts = [(x, y)]; a = rng.uniform(0, 6.28)
        for q in range(4):
            pts.append((pts[-1][0]+math.cos(a)*0.32*U+rng.uniform(-0.16, 0.16)*U, pts[-1][1]+math.sin(a)*0.32*U+rng.uniform(-0.16, 0.16)*U))
        d.line(pts, fill=(255,244,140), width=max(2, int(U*0.08)))
def draw_wind(d, x, y, U, t=0.0):
    for j in range(3):
        r = (0.7+j*0.4)*U; a0 = (t*260+j*120) % 360
        d.arc([x-r, y-r*0.45, x+r, y+r*0.45], a0, a0+210, fill=(210,236,246), width=max(2, int(U*0.07)))
def draw_speed(d, x, y, U, fx=1):
    for j in range(5):
        yy = y-0.5*U*j
        d.line([x-fx*0.9*U, yy, x-fx*(2.6+0.3*(j % 2))*U, yy], fill=(230,240,255), width=max(2, int(U*0.07)))
def draw_fire(d, x, y, U, t=0.0):
    for i, (ox, h, c) in enumerate(((-0.25, 1.1, (255,110,40)), (0.22, 1.4, (255,80,30)), (0.0, 0.85, (255,214,90)))):
        fl = 1+0.25*math.sin(t*18+i*2); hh = h*U*fl
        d.polygon([(x+ox*U-0.32*U, y), (x+ox*U+0.32*U, y), (x+ox*U+0.1*U*math.sin(t*12+i), y-hh)], fill=c)
    d.ellipse([x-0.34*U, y-0.28*U, x+0.34*U, y+0.28*U], fill=(255,236,150))
def draw_ice(d, x, y, U, t=0.0):
    for j in range(6):
        a = j*1.05+t*2.0; r = 0.75*U
        star4(d, x+math.cos(a)*r, y+math.sin(a)*r, 0.11*U, (210,244,255))
    for ang in (0, 1.05, 2.1):
        c, s = math.cos(ang), math.sin(ang)
        pts = [(0, -0.75), (0.22, 0), (0, 0.75), (-0.22, 0)]
        d.polygon([(x+(px*c-py*s)*U, y+(px*s+py*c)*U) for px, py in pts], fill=(176,228,255), outline=OL)
    d.ellipse([x-0.18*U, y-0.18*U, x+0.18*U, y+0.18*U], fill=(240,252,255))
def draw_bridge_piece(d, x, y, U, L=2.0, rot=0.0):
    c, s = math.cos(rot), math.sin(rot); lw = max(3, int(U*0.05))
    pts = [(-L/2, -0.18), (L/2, -0.18), (L/2, 0.28), (-L/2, 0.28)]
    P = [(x+(px*c-py*s)*U, y+(px*s+py*c)*U) for px, py in pts]
    poly(d, P, (150,104,64), lw)
    for i in range(int(L/0.5)+1):
        px = -L/2+i*0.5
        a = (x+(px*c+0.18*s)*U, y+(px*s-0.18*c)*U); b = (x+(px*c-0.28*s)*U, y+(px*s+0.28*c)*U)
        d.line([a, b], fill=(110,76,48), width=max(2, lw//2))
def draw_post(d, x, y, U, h=3.4):
    lw = max(3, int(U*0.05))
    rr(d, x-0.22*U, y-h*U, x+0.22*U, y+0.4*U, 0.06*U, (106,74,50), lw, shade=True, gloss=False)
def draw_rope(d, x, y, U):  # dummy; ropes drawn in world
    pass
def draw_calendar(d, x, y, U, month="DEC", day="31", col=(120,170,230), flip=0.0):
    lw = max(3, int(U*0.06))
    rr(d, x-2.2*U, y-4.8*U, x+2.2*U, y, 0.25*U, (250,248,240), lw, shade=False, gloss=False)
    d.rounded_rectangle([x-2.2*U+lw, y-4.8*U+lw, x+2.2*U-lw, y-3.5*U], 0.2*U, fill=col)
    for sx in (-1.2, 1.2): d.ellipse([x+sx*U-0.18*U, y-5.15*U, x+sx*U+0.18*U, y-4.6*U], fill=(80,80,96), outline=OL)
    d.text((x, y-4.15*U), month, font=F(0.85*U), fill=(255,255,255), anchor="mm")
    sq = 1-abs(math.cos(flip*math.pi)) if 0 < flip < 1 else 1.0
    d.text((x, y-1.75*U), day, font=F(2.0*U*max(0.15, sq if 0 < flip < 1 else 1)), fill=(50,40,60), anchor="mm")
def draw_clock(d, x, y, U, mina=0.0, houra=0.0, r=1.6):
    lw = max(3, int(U*0.06))
    ell(d, x-r*U, y-r*U, x+r*U, y+r*U, (252,246,228), lw)
    for k in range(12):
        a = k*math.pi/6
        d.line([x+math.sin(a)*r*0.75*U, y-math.cos(a)*r*0.75*U, x+math.sin(a)*r*0.88*U, y-math.cos(a)*r*0.88*U], fill=OL, width=max(2, lw-1))
    d.line([x, y, x+math.sin(mina)*r*0.8*U, y-math.cos(mina)*r*0.8*U], fill=OL, width=lw+1)
    d.line([x, y, x+math.sin(houra)*r*0.5*U, y-math.cos(houra)*r*0.5*U], fill=OL, width=lw+3)
    d.ellipse([x-0.12*U, y-0.12*U, x+0.12*U, y+0.12*U], fill=(220,60,70))
def draw_firework(d, x, y, U, age=0.0, col=(255,200,90)):
    if age <= 0 or age > 1.5: return
    for j in range(18):
        a = j*math.pi/9; r = age*2.6*U; dy = age*age*0.8*U; rad = 0.12*U*(1-age/1.6)+0.03*U
        d.ellipse([x+math.cos(a)*r-rad, y+math.sin(a)*r+dy-rad, x+math.cos(a)*r+rad, y+math.sin(a)*r+dy+rad], fill=col)
    if age < 0.25: d.ellipse([x-0.5*U, y-0.5*U, x+0.5*U, y+0.5*U], fill=(255,255,230))

# ---------------- scene ----------------
_bg = {}
def gradient(top, bot):
    key = (top, bot)
    if key not in _bg:
        tt = np.linspace(0, 1, RH)[:, None]**1.15
        arr = np.array(top)[None, :]*(1-tt)+np.array(bot)[None, :]*tt
        _bg[key] = Image.fromarray(np.repeat(arr[:, None, :], RW, axis=1).astype(np.uint8))
    return _bg[key]

def storm_sky(t, flash=0.0, top=(18,22,40), bot=(66,72,104), cloud1=(76,84,112), cloud2=(36,40,60)):
    img = gradient(top, bot).copy()
    rng = np.random.default_rng(21)
    for (col, alpha, speed, cnt, ymin, ymax) in ((cloud1, 170, 10, 7, 40, 720), (cloud2, 215, 24, 8, 0, 540)):
        m = Image.new('L', (RW//4, RH//4), 0); md = ImageDraw.Draw(m)
        for i in range(cnt):
            cx = ((rng.uniform(0, RW)+t*speed) % (RW+700))-350; cy = rng.uniform(ymin, ymax)
            for j in range(5):
                ox = rng.uniform(-170, 170); oy = rng.uniform(-40, 40); rx = rng.uniform(150, 290); ry = rng.uniform(50, 95)
                md.ellipse([(cx+ox-rx)/4, (cy+oy-ry)/4, (cx+ox+rx)/4, (cy+oy+ry)/4], fill=255)
        m = m.filter(ImageFilter.GaussianBlur(7)).resize((RW, RH), Image.BILINEAR).point(lambda v: int(v*alpha/255))
        img = Image.composite(Image.new('RGB', (RW, RH), col), img, m)
    if flash > 0.02: img = ImageChops.screen(img, Image.new('RGB', (RW, RH), (int(120*flash), int(130*flash), int(170*flash))))
    return img

class Scene:
    def __init__(self, cam, tgt, t=0.0, fov=60, haze=(40,50,72), amb=(140,150,188), flash=0.0, bolt=None, rain=1.0, slant=0.22):
        tgt = np.array(tgt, float); tgt[1] -= 1.2
        cam = tgt+(np.array(cam, float)-tgt)*1.35
        cam = cam+np.array([0.07*math.sin(t*1.3), 0.05*math.sin(t*1.9+1), 0])
        self.cam = cam
        fwd = tgt-cam; fwd /= np.linalg.norm(fwd)
        right = np.cross(fwd, [0, 1, 0]); right /= np.linalg.norm(right)
        self.M = np.stack([right, np.cross(right, fwd), fwd])
        self.f = (RH/2)/math.tan(math.radians(fov)/2)
        self.haze = haze; self.amb = np.array(amb, float); self.flash = flash; self.bolt = bolt; self.rain = rain; self.slant = slant
        self.items = []; self.bg = []; self.tiles = []; self.shadows = []; self.glows = []; self.t = t
    def P(self, pos):
        q = (np.asarray(pos, float)-self.cam)@self.M.T; z = max(q[2], 1e-3)
        return RW/2+self.f*q[0]/z, RH/2-self.f*q[1]/z, q[2], self.f/z
    def add(self, pos, fn, **kw):
        x, y, z, k = self.P(pos)
        if z > 0.6: self.items.append((z, fn, x, y, k, kw))
    def add_bg(self, pos, fn, **kw):
        x, y, z, k = self.P(pos)
        if z > 0.6: self.bg.append((z, fn, x, y, k, kw))
    def shadow(self, pos, r, flat=0.7):
        pts = [self.P((pos[0]+r*math.cos(2*math.pi*i/16), 0.02, pos[2]+r*flat*math.sin(2*math.pi*i/16))) for i in range(16)]
        if all(p[2] > 0.6 for p in pts): self.shadows.append([(p[0], p[1]) for p in pts])
    def glow(self, pos, r, col, inten=1.0):
        x, y, z, k = self.P(pos)
        if z > 0.6: self.glows.append((x, y, r*k, col, inten))
    def ground(self, colfn, size=3.0, n=20):
        for i in range(-n, n):
            for j in range(-n, n):
                x0, z0 = i*size, j*size
                self.tiles.append(([(x0,0,z0), (x0+size,0,z0), (x0+size,0,z0+size), (x0,0,z0+size)], colfn(x0+size/2, z0+size/2, (i+j) % 2), (x0+size/2, z0+size/2)))
    def hills(self, layers):
        for z, col, amp, seed in layers:
            rng = np.random.default_rng(seed)
            xs = np.linspace(-160, 160, 28); hs = amp*(0.55+0.45*np.sin(xs*0.045+seed)+0.15*rng.random(len(xs)))
            Pp = [self.P((x, h, z)) for x, h in zip(xs, hs)]
            base = [self.P((x, -2, z)) for x in (xs[0], xs[-1])]
            if all(p[2] > 0.6 for p in Pp):
                pts = [(p[0], p[1]) for p in Pp]+[(base[1][0], base[1][1]+300), (base[0][0], base[0][1]+300)]
                self.bg.append((z, lambda d, x, y, k, pts=pts, c=col: d.polygon(pts, fill=c), 0, 0, 1, {}))
    def render(self, skyimg, blur_bg=True):
        img = skyimg.copy(); d = ImageDraw.Draw(img)
        for z, fn, x, y, k, kw in sorted(self.bg, key=lambda a: -a[0]): fn(d, x, y, k, **kw)
        if self.bg and blur_bg: img = img.filter(ImageFilter.GaussianBlur(3)); d = ImageDraw.Draw(img)
        if self.tiles:
            V = np.array([t[0] for t in self.tiles], float).reshape(-1, 3)
            Q = (V-self.cam)@self.M.T; z = np.maximum(Q[:, 2], 1e-3)
            sx = (RW/2+self.f*Q[:, 0]/z).reshape(-1, 4); sy = (RH/2-self.f*Q[:, 1]/z).reshape(-1, 4); zc = Q[:, 2].reshape(-1, 4)
            for i in sorted(range(len(self.tiles)), key=lambda i: -zc[i].mean()):
                if (zc[i] < 0.5).any(): continue
                dist = np.linalg.norm(np.array([self.tiles[i][2][0], 0, self.tiles[i][2][1]])-self.cam)
                col = lerpc(self.tiles[i][1], self.haze, min(1.0, max(0.0, (dist-16)/60))*0.9)
                d.polygon([(sx[i][k], sy[i][k]) for k in range(4)], fill=col)
        if self.shadows:
            m = Image.new('L', (RW//3, RH//3), 0); md = ImageDraw.Draw(m)
            for pts in self.shadows: md.polygon([(x/3, y/3) for x, y in pts], fill=255)
            m = m.filter(ImageFilter.GaussianBlur(5)).resize((RW, RH), Image.BILINEAR).point(lambda v: int(v*0.6))
            lut = [int(v*0.55) for v in range(256)]+[int(v*0.6) for v in range(256)]+[int(v*0.8) for v in range(256)]
            img = Image.composite(img.point(lut), img, m); d = ImageDraw.Draw(img)
        for z, fn, x, y, k, kw in sorted(self.items, key=lambda a: -a[0]): fn(d, x, y, k, **kw)
        return self.light(img)
    def light(self, img):
        fl = min(1.0, self.flash)
        amb = self.amb*(1-fl*0.5)+np.array((236,240,255))*fl*0.5
        img = ImageChops.multiply(img, Image.new('RGB', (RW, RH), tuple(int(min(255, v)) for v in amb)))
        S4 = 4; gw, gh = RW//S4, RH//S4
        if self.glows:
            g = Image.new('RGB', (gw, gh), (0,0,0)); gd = ImageDraw.Draw(g)
            for x, y, r, col, inten in self.glows:
                for i in range(8):
                    f_ = (i+1)/8; rr_ = r*(1-f_*0.85)/S4
                    gd.ellipse([x/S4-rr_, y/S4-rr_, x/S4+rr_, y/S4+rr_], fill=tuple(int(v*inten*(f_**2)*0.9) for v in col))
            g = g.filter(ImageFilter.GaussianBlur(5)).resize((RW, RH), Image.BILINEAR)
            img = ImageChops.screen(img, g)
        if self.bolt is not None: img = self.draw_bolt(img)
        if self.rain > 0: img = self.draw_rain(img)
        if fl > 0.02: img = ImageChops.screen(img, Image.new('RGB', (RW, RH), (int(85*fl), int(92*fl), int(122*fl))))
        return img
    def draw_bolt(self, img):
        (x0, y0, z0), (x1, y1, z1) = self.bolt['top'], self.bolt['bot']
        a = self.P((x0, y0, z0)); b = self.P((x1, y1, z1)); rng = np.random.default_rng(self.bolt.get('seed', 3))
        pts = [(a[0], a[1])]; n = 12
        for i in range(1, n):
            q = i/n; pts.append((a[0]+(b[0]-a[0])*q+rng.uniform(-70, 70)*(1-q*0.4), a[1]+(b[1]-a[1])*q))
        pts.append((b[0], b[1]))
        m = Image.new('L', (RW, RH), 0); md = ImageDraw.Draw(m); md.line(pts, fill=255, width=14, joint="curve")
        br = pts[5]; md.line([br, (br[0]+120, br[1]+260), (br[0]+90, br[1]+420)], fill=200, width=7)
        glow = m.filter(ImageFilter.GaussianBlur(26)).point(lambda v: min(255, v*2))
        img = ImageChops.screen(img, Image.merge('RGB', (glow.point(lambda v: int(v*0.65)), glow.point(lambda v: int(v*0.75)), glow)))
        core = Image.new('L', (RW, RH), 0); ImageDraw.Draw(core).line(pts, fill=255, width=6, joint="curve")
        return Image.composite(Image.new('RGB', (RW, RH), (255,255,255)), img, core)
    def draw_rain(self, img):
        rng = np.random.default_rng(11); m = Image.new('L', (RW, RH), 0); md = ImageDraw.Draw(m); t = self.t
        for (n, ln, sp, wd, val) in ((150, 34, 1500, 2, 64), (110, 70, 2300, 3, 118)):
            xs = rng.uniform(-200, RW+200, n); ys = rng.uniform(0, RH+200, n)
            for i in range(n):
                y = (ys[i]+sp*t*self.rain) % (RH+200)-100; x = xs[i]-self.slant*y*0.6
                md.line([x, y, x-self.slant*ln, y+ln], fill=int(val*self.rain), width=wd)
        return Image.composite(Image.new('RGB', (RW, RH), (196,210,244)), img, m)

def flash_curve(t, events):
    v = 0.0
    for e, s in events: v = max(v, s*math.exp(-((t-e)/0.07)**2), 0.55*s*math.exp(-((t-e-0.2)/0.09)**2))
    return v
def bolt_on(t, events, dur=0.16):
    return any(e <= t <= e+dur for e, s in events)

# ---------------- post / grade ----------------
_yy, _xx = np.mgrid[0:OH, 0:OW]
_gcache = {}
GR = {'storm': ((215,225,255), (150,160,205), 0.35, 1.08, 1.07, 0.36),
      'warm': ((255,236,208), (206,172,150), 0.35, 1.08, 1.04, 0.28),
      'night': ((190,200,255), (110,110,185), 0.45, 1.1, 1.07, 0.34)}
def grade_img(key):
    if key not in _gcache:
        c0, c1, s, sat, con, vg = GR[key]
        u = (_xx/OW*0.45+_yy/OH*0.55)[:, :, None]
        col = np.array(c0)[None, None, :]*(1-u)+np.array(c1)[None, None, :]*u
        L = (255*(1-s)+col*s)
        v = 1-vg*(((_xx-OW/2)/(OW/2))**2+((_yy-OH/2)/(OH/2))**2)/2
        _gcache[key] = Image.fromarray(np.clip(L*np.clip(v, 0.55, 1)[:, :, None], 0, 255).astype(np.uint8))
    return _gcache[key]
def post(img, key):
    c0, c1, s, sat, con, vg = GR[key]
    img = ImageChops.multiply(img, grade_img(key))
    bl = img.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v*0.3))
    img = ImageChops.screen(img, bl)
    img = ImageEnhance.Color(img).enhance(sat)
    return ImageEnhance.Contrast(img).enhance(con)
