import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'engine'))
from common3 import *
from common3 import _fn, _char, _tag, _dot, _star, _heart, _big
from dogs_script import SCRIPT
NAME = 'dogs'
CAPS = [l for l, _ in SCRIPT]
HOT = {"dog", "crazy", "outfit", "morning.", "pink", "tutu!", "followed", "doggy", "door.", "Every", "barn.",
       "zip,", "zip!", "tiny", "raccoon,", "sewing", "machine!", "fashion", "show.", "nobody", "came.",
       "models,", "night!", "show,", "whole", "town!", "tutu...", "model", "outfit", "YOU", "pet?"}
DUR = durations(NAME, 11, [3.4, 2.8, 2.8, 2.8, 2.8, 3.0, 3.0, 2.8, 3.0, 3.2, 3.4])
START = list(np.cumsum([0]+DUR[:-1]))
HERO = dict(shirt=(90,190,240), hat=None, hair=(120,70,40))
TOWN = [dict(shirt=(120,200,120), hat='beanie', hatcol=(250,200,60), hair=(235,200,90)),
        dict(shirt=(150,120,230), hat=None, hair=(40,35,45)),
        dict(shirt=(240,110,130), hat=None, hair=(180,80,50)),
        dict(shirt=(250,170,80), hat='cap', hatcol=(250,250,250), hair=(60,40,30)),
        dict(shirt=(250,220,90), hat=None, hair=(200,200,210)),
        dict(shirt=(110,150,240), hat=None, hair=(90,60,40))]
BISCUIT = (236,186,104)
DOGS = [dict(fur=(250,250,248), spot=(70,60,60), outfit='cape'), dict(fur=(150,100,70), spot=None, outfit='pirate'),
        dict(fur=(70,66,76), spot=None, outfit='shades'), dict(fur=(220,220,226), spot=(180,140,100), outfit='crown'),
        dict(fur=(200,140,80), spot=None, outfit='bow')]
PINK = (255,150,200)

# ---------------- props ----------------
def draw_dog(d, x, y, U, fur=BISCUIT, spot=None, outfit=None, t=0.0, mood='happy', walk=0.0, wag=1.0, phase=0.0, twirl=0.0):
    lw = max(3, int(U*0.06)); ear = shd(fur, 0.72)
    bob = abs(math.sin(t*8+phase))*0.12*U*walk
    y0 = y; y = y-bob
    light = lit(fur, 1.08)
    # cape behind
    if outfit in ('cape', 'crown'):
        cc = (230,50,60) if outfit == 'cape' else (140,80,200)
        fl = math.sin(t*6+phase)*0.15*U
        poly(d, [(x-0.55*U, y-1.45*U), (x+0.55*U, y-1.45*U), (x+0.95*U+fl, y-0.15*U), (x-0.95*U+fl, y-0.15*U)], cc, lw)
    # tail
    a = math.pi-0.75+math.sin(t*14*wag+phase)*0.4*wag
    capsule(d, x+0.55*U, y-0.9*U, 0.7*U, 0.22*U, a, fur, lw)
    # back legs
    for sg in (-1, 1):
        lift = max(0.0, math.sin(t*8+phase+sg*1.6))*0.18*U*walk
        rr(d, x+sg*0.55*U-0.17*U, y-0.6*U-lift, x+sg*0.55*U+0.17*U, y0-lift, 0.12*U, shd(fur, 0.9), lw, shade=False, gloss=False)
    # body
    ell(d, x-0.72*U, y-1.55*U, x+0.72*U, y-0.25*U, fur, lw)
    d.ellipse([x-0.4*U, y-1.25*U, x+0.4*U, y-0.4*U], fill=light)
    if spot: d.ellipse([x+0.15*U, y-1.35*U, x+0.6*U, y-0.95*U], fill=spot)
    # front legs
    for sg in (-1, 1):
        lift = max(0.0, math.sin(t*8+phase+sg*1.6+1.6))*0.18*U*walk
        rr(d, x+sg*0.25*U-0.16*U, y-0.75*U-lift, x+sg*0.25*U+0.16*U, y0-lift, 0.12*U, fur, lw, shade=False, gloss=False)
        ell(d, x+sg*0.25*U-0.22*U, y0-0.16*U-lift, x+sg*0.25*U+0.22*U, y0+0.04*U-lift, light, lw)
    # outfit on body
    if outfit == 'tutu':
        for layer, (col, yy, w) in enumerate((((255,120,180), -0.62, 1.12), (PINK, -0.78, 1.0), ((255,200,230), -0.94, 0.86))):
            pts = []
            n = 9
            sp = twirl*0.25*U*math.sin(t*20)
            for i in range(n+1):
                px = x-w*U+2*w*U*i/n
                pts.append((px+sp*0.2, y+yy*U+(0.16*U if i % 2 == 0 else 0)))
            pts += [(x+w*0.7*U, y+(yy-0.3)*U), (x-w*0.7*U, y+(yy-0.3)*U)]
            poly(d, pts, col, lw)
    if outfit == 'bow':
        cx, cy = x, y-1.45*U
        poly(d, [(cx, cy), (cx-0.5*U, cy-0.25*U), (cx-0.5*U, cy+0.25*U)], (80,140,240), lw)
        poly(d, [(cx, cy), (cx+0.5*U, cy-0.25*U), (cx+0.5*U, cy+0.25*U)], (80,140,240), lw)
        ell(d, cx-0.13*U, cy-0.13*U, cx+0.13*U, cy+0.13*U, (60,110,210), lw)
        for px, py in ((-0.33, -0.05), (0.33, 0.05)): d.ellipse([cx+px*U-0.05*U, cy+py*U-0.05*U, cx+px*U+0.05*U, cy+py*U+0.05*U], fill=(255,255,255))
    if outfit == 'shades':
        d.arc([x-0.45*U, y-1.75*U, x+0.45*U, y-1.0*U], 20, 160, fill=(250,210,70), width=max(3, int(U*0.08)))
        ell(d, x-0.12*U, y-1.1*U, x+0.12*U, y-0.86*U, (250,210,70), lw)
    # head
    hx, hy = x, y-1.95*U
    for sg in (-1, 1):
        flap = math.sin(t*10+phase+sg)*0.06*U*(walk+twirl)
        ell(d, hx+sg*0.62*U-0.22*U, hy-0.45*U+flap, hx+sg*0.62*U+0.22*U, hy+0.35*U+flap, ear, lw)
    ell(d, hx-0.62*U, hy-0.6*U, hx+0.62*U, hy+0.55*U, fur, lw)
    if spot: d.ellipse([hx-0.5*U, hy-0.5*U, hx-0.1*U, hy-0.1*U], fill=spot)
    ell(d, hx-0.32*U, hy+0.0*U, hx+0.32*U, hy+0.45*U, light, lw)
    d.ellipse([hx-0.13*U, hy+0.02*U, hx+0.13*U, hy+0.2*U], fill=K)
    d.ellipse([hx-0.07*U, hy+0.04*U, hx-0.01*U, hy+0.09*U], fill=(255,255,255))
    ey = hy-0.2*U
    for sg in (-1, 1):
        ex = hx+sg*0.26*U; r = 0.1*U
        if mood == 'happy': d.arc([ex-r, ey-r, ex+r, ey+r], 200, 340, fill=K, width=lw)
        else:
            sc = 1.3 if mood == 'shock' else 1.0
            d.ellipse([ex-r*sc, ey-r*1.2*sc, ex+r*sc, ey+r*1.2*sc], fill=K)
            d.ellipse([ex-r*0.55, ey-r*0.8, ex-r*0.05, ey-r*0.3], fill=(255,255,255))
    my = hy+0.3*U
    if mood == 'shock': d.ellipse([hx-0.09*U, my, hx+0.09*U, my+0.16*U], fill=(110,40,60), outline=OL)
    else:
        d.arc([hx-0.15*U, my-0.08*U, hx, my+0.06*U], 20, 160, fill=K, width=max(2, lw-1))
        d.arc([hx, my-0.08*U, hx+0.15*U, my+0.06*U], 20, 160, fill=K, width=max(2, lw-1))
        if mood == 'happy': ell(d, hx-0.08*U, my+0.02*U, hx+0.08*U, my+0.2*U, (250,110,130), max(2, lw-1))
    d.ellipse([hx-0.48*U, hy+0.1*U, hx-0.3*U, hy+0.22*U], fill=(250,160,170))
    d.ellipse([hx+0.3*U, hy+0.1*U, hx+0.48*U, hy+0.22*U], fill=(250,160,170))
    # head outfits
    if outfit == 'shades':
        for sg in (-1, 1):
            rr(d, hx+sg*0.27*U-0.2*U, ey-0.14*U, hx+sg*0.27*U+0.2*U, ey+0.12*U, 0.06*U, (30,30,40), lw, shade=False, gloss=False)
            d.line([hx+sg*0.27*U-0.12*U, ey-0.06*U, hx+sg*0.27*U-0.02*U, ey-0.06*U], fill=(150,150,180), width=max(2, lw-1))
        d.line([hx-0.07*U, ey-0.04*U, hx+0.07*U, ey-0.04*U], fill=(30,30,40), width=lw)
    if outfit == 'pirate':
        poly(d, [(hx-0.85*U, hy-0.45*U), (hx+0.85*U, hy-0.45*U), (hx+0.5*U, hy-1.05*U), (hx, hy-0.85*U), (hx-0.5*U, hy-1.05*U)], (40,36,48), lw)
        d.ellipse([hx-0.1*U, hy-0.78*U, hx+0.1*U, hy-0.58*U], fill=(255,255,255))
        d.line([hx-0.55*U, hy-0.45*U, hx+0.1*U, ey+0.05*U], fill=(30,30,40), width=lw)
        ell(d, hx+0.12*U, ey-0.13*U, hx+0.4*U, ey+0.13*U, (30,30,40), lw)
    if outfit == 'crown':
        cy = hy-0.45*U
        poly(d, [(hx-0.42*U, cy), (hx+0.42*U, cy), (hx+0.46*U, cy-0.5*U), (hx+0.22*U, cy-0.25*U), (hx, cy-0.55*U), (hx-0.22*U, cy-0.25*U), (hx-0.46*U, cy-0.5*U)], (250,206,70), lw)
        d.ellipse([hx-0.07*U, cy-0.2*U, hx+0.07*U, cy-0.06*U], fill=(230,60,90))
    if outfit == 'tutu':
        for sg in (-1, 1): ell(d, hx+sg*0.22*U-0.2*U, hy-0.75*U, hx+sg*0.22*U+0.2*U, hy-0.5*U, PINK, lw)
        ell(d, hx-0.09*U, hy-0.7*U, hx+0.09*U, hy-0.54*U, (255,110,170), lw)
    if outfit == 'cape':
        rr(d, hx-0.55*U, ey-0.15*U, hx+0.55*U, ey+0.1*U, 0.08*U, (230,50,60), lw, shade=False, gloss=False)
        for sg in (-1, 1): d.ellipse([hx+sg*0.26*U-0.07*U, ey-0.07*U, hx+sg*0.26*U+0.07*U, ey+0.05*U], fill=(255,255,255))
_dog = _fn(draw_dog)

def draw_raccoon(d, x, y, U, t=0.0, mood='happy', arms='down', tape=True, tear=0.0, phase=0.0):
    lw = max(3, int(U*0.06)); grey = (150,150,168); dark = (70,68,84); belly = (226,224,232)
    bob = math.sin(t*3+phase)*0.04*U
    if arms == 'cheer': bob = -abs(math.sin(t*6))*0.25*U
    y = y+bob
    # tail
    a = math.pi*0.3+math.sin(t*4)*0.2
    tx, ty = x+0.55*U, y-0.4*U
    for i in range(5):
        cx_ = tx+math.cos(-a)*0.25*U*i; cy_ = ty+math.sin(-a)*0.25*U*i
        r = 0.3*U
        ell(d, cx_-r, cy_-r, cx_+r, cy_+r, dark if i % 2 else grey, lw)
    # feet + body
    for sg in (-1, 1): ell(d, x+sg*0.3*U-0.22*U, y-0.15*U, x+sg*0.3*U+0.22*U, y+0.05*U, dark, lw)
    ell(d, x-0.62*U, y-1.35*U, x+0.62*U, y, grey, lw)
    d.ellipse([x-0.36*U, y-1.0*U, x+0.36*U, y-0.12*U], fill=belly)
    # arms
    if arms == 'cheer': ang = (-2.6, 2.6)
    elif arms == 'sew': ang = (-1.3+0.2*math.sin(t*20), 1.3-0.2*math.sin(t*20+1))
    elif arms == 'point': ang = (-0.3, 1.6)
    else: ang = (-0.3, 0.3)
    for sg, aa in zip((-1, 1), ang):
        capsule(d, x+sg*0.48*U, y-1.0*U, 0.6*U, 0.22*U, aa if sg > 0 else aa, grey, lw)
    if tape:
        d.line([x-0.5*U, y-1.25*U, x-0.2*U, y-0.4*U], fill=(250,214,70), width=max(3, int(U*0.1)))
        d.line([x+0.5*U, y-1.25*U, x+0.25*U, y-0.5*U], fill=(250,214,70), width=max(3, int(U*0.1)))
    # head
    hx, hy = x, y-1.75*U
    for sg in (-1, 1):
        poly(d, [(hx+sg*0.3*U, hy-0.45*U), (hx+sg*0.62*U, hy-0.85*U), (hx+sg*0.66*U, hy-0.25*U)], grey, lw)
        d.polygon([(hx+sg*0.4*U, hy-0.45*U), (hx+sg*0.58*U, hy-0.7*U), (hx+sg*0.58*U, hy-0.38*U)], fill=(250,180,190))
    ell(d, hx-0.72*U, hy-0.6*U, hx+0.72*U, hy+0.5*U, grey, lw)
    d.ellipse([hx-0.4*U, hy+0.0*U, hx+0.4*U, hy+0.48*U], fill=belly)
    d.ellipse([hx-0.66*U, hy-0.32*U, hx+0.66*U, hy+0.08*U], fill=dark)
    for sg in (-1, 1): d.arc([hx+sg*0.28*U-0.22*U, hy-0.5*U, hx+sg*0.28*U+0.22*U, hy-0.2*U], 200, 340, fill=(250,250,255), width=lw)
    ey = hy-0.12*U
    for sg in (-1, 1):
        ex = hx+sg*0.28*U; r = 0.15*U
        if mood == 'happy': d.arc([ex-r, ey-r, ex+r, ey+r], 200, 340, fill=(255,255,255), width=lw+1)
        else:
            d.ellipse([ex-r, ey-r*1.15, ex+r, ey+r*1.15], fill=(255,255,255)); d.ellipse([ex-r*0.7, ey-r*0.8, ex+r*0.7, ey+r*0.8], fill=K)
            d.ellipse([ex-r*0.5, ey-r*0.6, ex-r*0.05, ey-r*0.15], fill=(255,255,255))
            if mood == 'sad': d.line([ex-r*1.2, ey-r*1.7-sg*0.05*U, ex+r*1.2, ey-r*1.7+sg*0.05*U], fill=K, width=lw)
    d.ellipse([hx-0.11*U, hy+0.08*U, hx+0.11*U, hy+0.22*U], fill=K)
    my = hy+0.3*U
    if mood == 'sad': d.arc([hx-0.13*U, my, hx+0.13*U, my+0.14*U], 200, 340, fill=K, width=lw)
    elif mood == 'shock': d.ellipse([hx-0.08*U, my-0.02*U, hx+0.08*U, my+0.14*U], fill=(110,40,60), outline=OL)
    else: d.chord([hx-0.15*U, my-0.06*U, hx+0.15*U, my+0.14*U], 0, 180, fill=(110,40,60), outline=OL)
    for sg in (-1, 1): d.ellipse([hx+sg*0.45*U-0.09*U, hy+0.12*U, hx+sg*0.45*U+0.09*U, hy+0.22*U], fill=(250,150,170))
    if tear > 0:
        q = (t*0.9) % 1.0
        for sg, qq in ((-1, q), (1, (q+0.5) % 1)):
            tx_ = hx+sg*0.3*U; ty_ = ey+0.15*U+qq*0.4*U
            d.ellipse([tx_-0.07*U, ty_-0.1*U, tx_+0.07*U, ty_+0.1*U], fill=(130,205,255), outline=OL)
    # tiny pink bow
    bx, by = hx+0.42*U, hy-0.62*U
    poly(d, [(bx, by), (bx-0.22*U, by-0.13*U), (bx-0.22*U, by+0.13*U)], PINK, max(2, lw-1))
    poly(d, [(bx, by), (bx+0.22*U, by-0.13*U), (bx+0.22*U, by+0.13*U)], PINK, max(2, lw-1))
_coon = _fn(draw_raccoon)

def draw_machine(d, x, y, U, t=0.0, run=True):
    lw = max(3, int(U*0.05)); body = (110,200,200)
    rr(d, x-1.1*U, y-0.35*U, x+1.1*U, y, 0.08*U, shd(body, 0.85), lw, shade=False, gloss=False)
    rr(d, x+0.4*U, y-1.5*U, x+0.95*U, y-0.3*U, 0.12*U, body, lw)
    rr(d, x-0.95*U, y-1.5*U, x+0.95*U, y-1.05*U, 0.15*U, body, lw)
    rr(d, x-0.95*U, y-1.1*U, x-0.6*U, y-0.6*U, 0.06*U, body, lw, shade=False, gloss=False)
    nd = (math.sin(t*30) if run else 0)*0.12*U
    d.line([x-0.78*U, y-0.6*U, x-0.78*U, y-0.4*U+nd], fill=(220,220,230), width=lw)
    rr(d, x-0.2*U, y-1.85*U, x+0.1*U, y-1.5*U, 0.06*U, (255,120,170), lw, shade=False, gloss=False)
    d.ellipse([x+0.6*U, y-1.0*U, x+0.8*U, y-0.8*U], fill=(255,220,90), outline=OL)
    # fabric strip
    d.polygon([(x-1.6*U, y-0.35*U), (x-0.6*U, y-0.35*U), (x-0.6*U, y-0.15*U), (x-1.6*U, y-0.05*U)], fill=PINK, outline=OL)
_mach = _fn(draw_machine)

def draw_crate(d, x, y, U, w=2.6, h=1.2):
    lw = max(3, int(U*0.05))
    rr(d, x-w/2*U, y-h*U, x+w/2*U, y, 0.06*U, (190,140,90), lw, shade=True, gloss=False)
    d.line([x-w/2*U, y-h/2*U, x+w/2*U, y-h/2*U], fill=(140,96,60), width=lw)
_crate = _fn(draw_crate)

def draw_barn(d, x, y, U, glow=1.0, w=9.0, h=5.0):
    lw = max(3, int(U*0.06)); red = (200,70,70)
    rr(d, x-w/2*U, y-h*U, x+w/2*U, y, 0.1*U, red, lw)
    poly(d, [(x-(w/2+0.6)*U, y-h*U), (x-w/2*U, y-(h+1.8)*U), (x, y-(h+3.2)*U), (x+w/2*U, y-(h+1.8)*U), (x+(w/2+0.6)*U, y-h*U)], (150,60,60), lw)
    dw = 1.7
    d.rectangle([x-dw*U, y-3.4*U, x+dw*U, y], fill=lerpc((60,40,40), (255,220,140), glow), outline=OL, width=lw)
    for sg in (-1, 1):
        ox = x+sg*(dw+1.2)*U
        rr(d, ox-1.1*U, y-3.4*U, ox+1.1*U, y, 0.05*U, (236,232,226), lw, shade=False, gloss=False)
        d.rectangle([ox-0.95*U, y-3.25*U, ox+0.95*U, y-0.15*U], fill=red)
        d.line([ox-0.95*U, y-3.25*U, ox+0.95*U, y-0.15*U], fill=(236,232,226), width=lw)
        d.line([ox+0.95*U, y-3.25*U, ox-0.95*U, y-0.15*U], fill=(236,232,226), width=lw)
    rr(d, x-0.7*U, y-(h+1.9)*U, x+0.7*U, y-(h+0.6)*U, 0.1*U, lerpc((60,50,60), (255,220,140), glow), lw, shade=False, gloss=False)
_barn = _fn(draw_barn)

def draw_wall(d, x, y, U, w=40.0, h=16.0):
    d.rectangle([x-w/2*U, y-h*U, x+w/2*U, y], fill=(120,70,60))
    for i in range(int(w)):
        px = x-w/2*U+i*U
        d.line([px, y-h*U, px, y], fill=(96,54,48), width=max(2, int(U*0.06)))
    d.rectangle([x-w/2*U, y-0.4*U, x+w/2*U, y], fill=(90,50,44))
_wall = _fn(draw_wall)

def draw_bulb(d, x, y, U):
    d.line([x, y-6*U, x, y-0.3*U], fill=(40,30,30), width=max(2, int(U*0.04)))
    ell(d, x-0.3*U, y-0.4*U, x+0.3*U, y+0.2*U, (255,236,160), max(2, int(U*0.04)))
_bulb = _fn(draw_bulb)

def draw_chair(d, x, y, U, col=(230,90,90)):
    lw = max(2, int(U*0.05))
    rr(d, x-0.45*U, y-2.0*U, x+0.45*U, y-1.0*U, 0.1*U, col, lw, shade=False, gloss=False)
    rr(d, x-0.5*U, y-1.1*U, x+0.5*U, y-0.85*U, 0.06*U, shd(col, 0.85), lw, shade=False, gloss=False)
    for sg in (-1, 1): d.line([x+sg*0.4*U, y-0.85*U, x+sg*0.4*U, y], fill=OL, width=lw)
_chair = _fn(draw_chair)

def draw_banner(d, x, y, U, text="FASHION SHOW", col=(255,190,220)):
    f = F(0.6*U); w = d.textlength(text, font=f)+0.9*U; h = 0.95*U; lw = max(3, int(U*0.05))
    for sg in (-1, 1): d.line([x+sg*(w/2-0.2*U), y, x+sg*(w/2-0.2*U), y+6*U], fill=(110,80,60), width=max(3, int(U*0.12)))
    d.rounded_rectangle([x-w/2-lw, y-h/2-lw, x+w/2+lw, y+h/2+lw], 0.2*U, fill=OL)
    d.rounded_rectangle([x-w/2, y-h/2, x+w/2, y+h/2], 0.18*U, fill=col)
    d.text((x, y), text, font=f, fill=(120,30,80), anchor="mm")
    for i in range(7): star4(d, x-w/2+w*(i+0.5)/7, y-h/2-0.3*U, 0.12*U, (255,236,140))
_banner = _fn(draw_banner)

def draw_flap(d, x, y, U, open_=0.0):
    lw = max(2, int(U*0.05))
    rr(d, x-0.6*U, y-1.2*U, x+0.6*U, y, 0.12*U, (60,40,40), lw, shade=False, gloss=False)
    h = 1.1*(1-open_)
    if h > 0.05: rr(d, x-0.5*U, y-1.1*U, x+0.5*U, y-(1.1-h)*U, 0.1*U, (200,170,130), lw, shade=False, gloss=False)
_flap = _fn(draw_flap)
_house = _fn(draw_house); _stree = _fn(draw_sumtree); _bush = _fn(draw_bush2); _fence = _fn(draw_fence)
def _lamp(d, x, y, k): draw_lamp(d, x, y, k)

# ---------------- worlds ----------------
def grass(cx, cz, par): return (124,204,100) if par else (114,194,92)
def street_g(cx, cz, par):
    if -2.0 < cz < 3.0: return (206,196,186) if par else (196,186,176)
    return grass(cx, cz, par)
def grass_n(cx, cz, par): return shd(grass(cx, cz, par), 0.5)
def plank(cx, cz, par): return (150,104,70) if par else (138,94,62)
def runway_g(cx, cz, par):
    if abs(cx) < 2.0 and cz > -12: return (236,80,120) if par else (226,70,110)
    return (214,200,186) if par else (200,186,172)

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

WALLS = [(250,190,190), (250,230,160), (190,240,200), (230,200,250), (250,210,170), (170,210,250)]
ROOFS = [(200,90,90), (220,150,70), (80,160,110), (150,100,200), (210,120,80), (80,110,200)]
def street(S, t, night=False, ground=None):
    S.hills([(-100, (150,200,150) if not night else (50,60,100), 20, 1), (-80, (120,190,130) if not night else (40,50,90), 12, 2)])
    S.ground(ground or (grass_n if night else street_g), size=2.0, n=22)
    for i, x in enumerate((-22, -13, -4.5, 4.5, 13, 22)):
        S.add((x, 0, -12), _house, w=6, h=4.2, wall=WALLS[i], roof=ROOFS[i], warm=night)
    for x in (-17.5, 17.5, -8.8, 8.8): S.add((x, 0, -9), _stree, s=1.0)
def barn_in(S, t):
    S.ground(plank, size=2.0, n=16)
    S.add((0, 0, -6), _wall)
    S.add((0, 7.5, -3.5), _bulb, s=1.0); S.glow((0, 7.4, -3.5), 8, (255,220,150), 0.9)
    for x in (-6.5, 6.5): S.add((x, 0, -5), _fn(lambda d, x, y, U: rr(d, x-1.4*U, y-1.6*U, x+1.4*U, y, 0.2*U, (230,200,110), max(3, int(U*0.05)))))
def mk(cam, tgt, t, kind='day'):
    if kind == 'night': return Scene(cam, tgt, t, amb=(178,182,236), haze=(40,40,80), rain=0.0)
    if kind == 'in': return Scene(cam, tgt, t, amb=(255,232,200), haze=(80,50,40), rain=0.0)
    return Scene(cam, tgt, t, amb=(255,252,244), haze=(200,226,250), rain=0.0)
IN_SKY = None
def in_sky(): return gradient((60,36,36), (90,56,48))

def dog(S, pos, t, s=1.0, **kw):
    if pos[1] < 0.6: S.shadow((pos[0], 0, pos[2]), 0.75*s)
    S.add(pos, _dog, s=s, t=t, **kw)
def coon(S, pos, t, s=1.0, **kw):
    S.add(pos, _coon, s=s, t=t, **kw)

def build(si, t, p):
    T = START[si]+t
    if si == 0:
        S = mk((lerp(-0.5, 0.4, p), 3.4, lerp(8.6, 7.8, ease(p))), (0, 2.2, -1), t); street(S, t)
        lanes = [(-4.6, -0.6), (-2.4, 1.4), (2.4, 1.4), (4.6, -0.6)]
        for k, (px, pz) in enumerate(lanes):
            kid(S, (px, 0, pz-1.6), t, 1.05, anim='flail' if k % 2 else 'point', mood='shock', phase=k*1.3, fx=-1 if px > 0 else 1, **TOWN[k])
            dog(S, (px+(0.8 if px < 0 else -0.8), 0, pz), t, 1.0, walk=1.0, phase=k, **DOGS[k])
        kid(S, (-0.9, 0, 1.6), t, 1.2, anim='flail', mood='shock', phase=0.3, **HERO)
        dog(S, (1.0, 0, 3.2), t, 1.1, fur=BISCUIT, outfit='tutu', walk=1.0, mood='happy', twirl=0.5)
        if t > 0.3: S.add((-0.9, 5.3, 1.6), _big, text="?!", s=0.9, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 1:
        S = mk((0.4, 2.8, lerp(7.0, 6.0, ease(p))), (0.4, 2.0, 0), t); street(S, t)
        kid(S, (-1.8, 0, -0.6), t, 1.15, anim='flail', mood='shock', phase=0.3, fx=1, **HERO)
        tw = 1.0 if t > 0.4 else 0.0
        dog(S, (1.4, 0, 0.6), t, 1.25, fur=BISCUIT, outfit='tutu', mood='happy', twirl=tw, wag=1.5)
        if tw: sparkle(S, (1.4, 2.0, 0.8), ((t-0.4)*0.8) % 1.0, col=(255,190,230))
        if t > 0.7: S.add((1.2, 4.5, 0.4), _big, text="A TUTU?!", s=0.5, col=(255,170,220))
        return S, summer_sky(T), 'sum'
    if si == 2:
        S = mk((lerp(-0.8, 0.4, p), 3.2, 8.0), (0.0, 2.2, -1), t, 'night'); street(S, t, True)
        S.add((0.5, 0, -3.5), _house, w=7, h=4.6, wall=(170,210,250), roof=(80,110,200), warm=True)
        S.add((-1.6, 0, -3.4), _flap, s=1.0, open_=1.0 if t < 1.2 else 0.3*math.sin(t*8)**2)
        S.glow((-1.0, 3.0, -3.3), 4, (255,220,150), 0.5)
        q = min(1.0, t/2.2)
        dog(S, (lerp(-1.6, 3.6, q), 0, lerp(-3.0, -0.5, q)), t, 0.9, fur=BISCUIT, outfit=None, walk=1.0, mood='calm')
        kid(S, (lerp(-2.6, 1.2, min(1, max(0, (t-0.6)/2.4))), 0, lerp(-2.6, 1.0, min(1, max(0, (t-0.6)/2.4)))), t, 1.0, anim='walk', mood='focus', phase=0.3, **HERO)
        S.add((-1.0, 0, -3.2), _tag, text="MY HOUSE", s=0.0001)
        return S, night_sky(T), 'night'
    if si == 3:
        S = mk((lerp(0.6, 0.0, p), 3.6, lerp(9.6, 8.8, ease(p))), (0, 2.6, -4), t, 'night')
        S.hills([(-60, (40,50,90), 10, 3), (-90, (30,36,70), 18, 4)])
        S.ground(grass_n, size=2.0, n=22)
        S.add((0, 0, -8), _barn, glow=1.0)
        S.glow((0, 1.8, -7.8), 6, (255,210,130), 0.8)
        for k in range(5):
            q = ((t*0.32+k*0.2) % 1.0)
            dog(S, (lerp(-6.0, 0.0, q), 0, lerp(1.0, -7.6, q)), t, 1.0, walk=1.0, phase=k, mood='calm', **DOGS[k])
        S.add((3.2, 0, 1.0), _fence, L=4.0)
        kid(S, (3.2, -1.6+0.3*ease(min(1, t/0.8)), 0.6), t, 1.05, anim='hands', mood='shock', phase=0.3, fx=-1, shadow=False, **HERO)
        S.add((3.2, 0, 1.05), _fence, L=4.0)
        return S, night_sky(T), 'night'
    if si == 4:
        S = mk((lerp(-0.3, 0.3, p), 3.4, lerp(8.4, 7.6, ease(p))), (0, 3.2, -2), t, 'in'); barn_in(S, t)
        for k, px in enumerate((-4.2, -2.4, 2.4, 4.2)):
            dog(S, (px, 0, -2.6+abs(px)*0.2), t, 0.95, mood='calm', **dict(DOGS[k], outfit=None))
        S.add((0, 0, -3.6), _crate, s=1.0)
        S.add((0, 1.2, -3.5), _mach, s=1.0, t=t)
        for k, w in enumerate(("ZIP!", "ZIP!", "ZIP!")):
            if t > 0.35+k*0.45: S.add((-2.0+k*2.0, 5.6-k*0.3, -2.4), _big, text=w, s=0.55, col=(255,236,140))
        kid(S, (2.6, 0, 1.6), t, 1.0, anim='hands', mood='shock', phase=0.3, fx=-1, **HERO)
        return S, in_sky(), 'warmin'
    if si == 5:
        S = mk((0.3, 3.0, lerp(6.4, 5.6, ease(p))), (0.2, 2.8, -1), t, 'in'); barn_in(S, t)
        S.add((0, 0, -1.2), _crate, s=1.1)
        S.add((-0.9, 1.32, -1.0), _mach, s=0.9, t=t)
        pop = ease(min(1.0, t/0.4))
        coon(S, (1.0, 1.32, -0.9), t, 1.1*pop+0.01, mood='happy' if t > 1.2 else 'shock', arms='cheer' if t > 1.2 else 'sew')
        if t > 0.4: sparkle(S, (1.0, 3.0, -0.8), (t-0.4)*0.9, col=(255,220,240))
        if t > 1.3: S.add((1.2, 5.2, -0.8), _big, text="hi!", s=0.45, col=(255,236,140))
        return S, in_sky(), 'warmin'
    if si == 6:
        S = mk((lerp(0.0, 0.4, p), 3.2, lerp(8.0, 7.2, ease(p))), (0.2, 3.0, -2), t, 'in'); barn_in(S, t)
        S.add((0, 4.6, -4.4), _banner, s=0.85)
        for k, px in enumerate((-3.0, -1.5, 0.0, 1.5, 3.0)):
            S.add((px, 0, 0.8), _chair, s=0.9, col=[(230,90,90), (90,160,230), (250,200,70), (120,200,120), (200,130,230)][k])
        coon(S, (0.0, 0, -2.6), t, 1.25, mood='sad' if t > 0.5 else 'happy', arms='down', tear=1.0 if t > 0.9 else 0.0)
        return S, in_sky(), 'warmin'
    if si == 7:
        S = mk((lerp(-0.4, 0.4, p), 3.4, 9.0), (0, 3.0, -2), t, 'in'); barn_in(S, t)
        S.add((0, 4.6, -4.4), _banner, s=0.85)
        outs = ['cape', 'pirate', 'shades', 'crown', 'bow', 'tutu']
        for k in range(3):
            q = ((t*0.38+k/3) % 1.0)
            o = outs[(int(t*0.38+k/3)*3+k) % 6]
            fur = BISCUIT if o == 'tutu' else DOGS[k]['fur']
            dog(S, (lerp(-6.5, 6.5, q), 0, -1.2+math.sin(q*math.pi)*1.6), t, 1.0, walk=1.0, phase=k, fur=fur, outfit=o, mood='happy')
        coon(S, (-2.4, 0, 2.2), t, 1.05, mood='happy', arms='cheer')
        kid(S, (2.6, 0, 2.2), t, 0.9, anim='cheer', mood='joy', phase=0.3, fx=-1, **HERO)
        if t > 0.8: hearts(S, -2.4, 4.6, 2.2, t, 3, 0.8)
        return S, in_sky(), 'warmin'
    if si == 8:
        S = mk((lerp(-0.6, 0.6, p), 4.2, lerp(10.0, 9.2, ease(p))), (0, 2.6, -3), t); street(S, t, ground=runway_g)
        S.add((0, 6.6, -9), _banner, s=1.2)
        for k, (px, pz) in enumerate(((-4.6, -3.0), (-4.0, 0.0), (-4.6, 3.0), (4.6, -3.0), (4.0, 0.0), (4.6, 3.0))):
            kid(S, (px*0.85, 0, pz), t, 1.0, anim='cheer', mood='joy', phase=k*1.1, fx=-1 if px > 0 else 1, **TOWN[k])
        for k in range(3):
            q = min(1.0, max(0.0, (t-k*0.7)/2.4))
            if q > 0: dog(S, (0.0, 0, lerp(-9.0, 3.0, q)-k*0.0), t, 1.0, walk=1.0, phase=k, mood='happy', **DOGS[k])
        coon(S, (-1.6, 0, -8.2), t, 1.2, mood='happy', arms='cheer')
        kid(S, (1.6, 0, -8.2), t, 1.0, anim='point', mood='joy', phase=0.3, **HERO)
        if t > 0.5: S.add((0, 9.4, -6), _big, text="SHOW TIME!", s=0.8, col=(255,236,140))
        return S, summer_sky(T), 'sum'
    if si == 9:
        S = mk((0.3, 2.8, lerp(7.4, 6.6, ease(p))), (0.2, 2.0, 0), t); street(S, t)
        S.add((-1.0, 0, -3.5), _house, w=7, h=4.6, wall=(170,210,250), roof=(80,110,200), warm=False)
        q = ease(min(1.0, t/1.2))
        kid(S, (-1.4, 0, 0.4), t, 1.1, anim='hands' if q < 1 else 'wave', mood='smug' if q >= 1 else 'shock', phase=0.3, **HERO)
        dog(S, (lerp(5.0, 1.4, q), 0, 1.0), t, 1.2, fur=BISCUIT, outfit='tutu', walk=1.0-q, twirl=1.0 if q >= 1 else 0.0, mood='happy')
        if q >= 1 and (t % 1.6) > 0.7: S.add((1.5, 4.3, 1.1), _big, text="pose!", s=0.45, col=(255,190,230))
        return S, summer_sky(T), 'sum'
    S = mk((lerp(-0.4, 0.4, p), 3.8, lerp(9.4, 8.8, ease(p))), (0, 3.4, -3), t); street(S, t, ground=runway_g)
    S.add((0, 6.6, -9), _banner, s=1.2)
    for k, (px, pz) in enumerate(((-4.6, -3.0), (-4.0, 0.0), (4.6, -3.0), (4.0, 0.0))):
        kid(S, (px, 0, pz), t, 1.0, anim='cheer', mood='joy', phase=k*1.1, fx=-1 if px > 0 else 1, **TOWN[k])
    for k, o in enumerate(('crown', 'tutu', 'pirate')):
        fur = BISCUIT if o == 'tutu' else DOGS[k]['fur']
        dog(S, ((k-1)*1.9, 0, 1.0-abs(k-1)*1.2), t, 1.05, fur=fur, outfit=o, mood='happy', phase=k)
    coon(S, (0.0, 0, -6.5), t, 1.3, mood='happy', arms='cheer')
    return S, summer_sky(T), 'sum'

def frame(si, t, p): return frame_generic(__import__(__name__), si, t, p)
def ending(img, t):
    chips(img, t, [("Superhero cape", (255,170,170)), ("Pirate hat", (200,200,220)), ("Pink tutu", (255,190,225)),
                   ("Royal crown", (255,225,130)), ("Cool shades", (170,220,255)), ("Bow tie", (190,230,170))])
TESTPTS = [(0, 0.0), (0, 1.6), (1, 1.2), (2, 0.6), (2, 2.4), (3, 0.5), (3, 2.2), (4, 1.6), (5, 0.2), (5, 1.8), (6, 1.6), (7, 0.8), (7, 2.2), (8, 1.6), (9, 0.4), (9, 2.4), (10, 2.4)]

def audio():
    A = Audio(__import__(__name__)); S_ = START; tot = A.total
    sc = [523.3, 587.3, 659.3, 784, 880, 1046.5]
    groove(A, 0, S_[2], sc, [65.4, 87.3, 98, 65.4], 116, [[0,-1,2,-1,4,-1,2,-1,3,-1,1,-1,2,-1,-1,-1]], v=0.08)
    pop(A, 0.3, 0.35)
    for j, f in enumerate((784, 988, 1175)): ding(A, S_[1]+0.4+j*0.1, f, 0.15)
    whoosh(A, S_[1]+0.45, 0.4)
    tension(A, S_[2], S_[5]+0.2, 69.3, 0.12)
    for q in range(6): pop(A, S_[2]+0.3+q*0.4, 0.08)
    for k in range(3):
        kk = ar(0.3); A.put(A.sfx, hp(A.rng.standard_normal(len(kk)), 2500)*0.14*(0.5+0.5*np.sign(np.sin(kk*90))), S_[4]+0.35+k*0.45)
    riser(A, S_[4]+1.6, 0.9, 0.2)
    for j, f in enumerate((784, 988, 1175)): ding(A, S_[5]+0.4+j*0.12, f, 0.16)
    for i, f in enumerate((440, 415, 392, 370)): A.put(A.mus, pluck(f, 0.9, 0.08), S_[6]+0.3+i*0.4)
    groove(A, S_[7], tot, sc, [65.4, 87.3, 98, 65.4], 122,
           [[0,-1,2,-1,3,-1,4,-1,5,-1,4,-1,3,-1,2,-1], [3,-1,4,-1,5,-1,4,-1,3,-1,2,-1,0,-1,2,-1]], v=0.11)
    for k in range(4): pop(A, S_[7]+0.4+k*0.6, 0.22)
    cheer(A, S_[8]+0.4, DUR[8]-0.5)
    for j, f in enumerate((1046.5, 1318.5, 1568)): ding(A, S_[9]+1.2+j*0.1, f, 0.15)
    for j, f in enumerate((1175, 1568, 1976)): ding(A, S_[10]+0.8+j*0.12, f, 0.16)
    finish_audio(A, f"{V3}/dogs_mix.wav")

if __name__ == "__main__": main(__import__(__name__))
