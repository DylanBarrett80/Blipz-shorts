import math, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
from eng import *

# ================= SNOW =================
def draw_snowman(d, x, y, U, mood='happy', t=0.0, scarf=(220,60,70), lean=0.0, tiny=False):
    lw = max(3, int(U*0.06)); white = (246,250,255); sh = (200,214,240)
    x2 = x+lean*U
    for (cx, cy, r) in ((x, y-1.0*U, 1.05), ((x+x2)/2, y-2.55*U, 0.78), (x2, y-3.75*U, 0.58)):
        ell(d, cx-r*U, cy-r*U, cx+r*U, cy+r*U, white, lw)
        d.pieslice([cx-r*U, cy-r*U, cx+r*U, cy+r*U], -60, 60, fill=sh)
    hx, hy = x2, y-3.75*U
    for sg in (-1, 1): d.ellipse([hx+sg*0.2*U-0.07*U, hy-0.18*U, hx+sg*0.2*U+0.07*U, hy-0.02*U], fill=K)
    d.polygon([(hx-0.05*U, hy+0.02*U), (hx+0.05*U, hy+0.08*U), (hx+0.55*U, hy+0.12*U)], fill=(255,140,40), outline=OL)
    if mood == 'happy':
        for j in range(5): a = math.radians(30+j*30); d.ellipse([hx-math.cos(a)*0.28*U-0.04*U, hy+0.2*U+math.sin(a)*0.12*U-0.04*U, hx-math.cos(a)*0.28*U+0.04*U, hy+0.2*U+math.sin(a)*0.12*U+0.04*U], fill=K)
    for j in range(3): d.ellipse([(x+x2)/2-0.06*U, y-2.85*U+j*0.3*U, (x+x2)/2+0.06*U, y-2.73*U+j*0.3*U], fill=K)
    d.rounded_rectangle([hx-0.62*U, hy+0.38*U, hx+0.62*U, hy+0.62*U], 0.1*U, fill=scarf, outline=OL, width=max(2, lw//2))
    d.rectangle([hx+0.2*U, hy+0.5*U, hx+0.45*U, hy+1.2*U], fill=scarf, outline=OL)
    for sg in (-1, 1):
        ax = (x+x2)/2+sg*0.7*U; ay = y-2.7*U
        d.line([ax, ay, ax+sg*0.9*U, ay-0.6*U], fill=(110,76,48), width=max(2, lw))
        d.line([ax+sg*0.6*U, ay-0.4*U, ax+sg*0.75*U, ay-0.75*U], fill=(110,76,48), width=max(2, lw-1))
    if not tiny:
        rr(d, hx-0.5*U, hy-0.95*U, hx+0.5*U, hy-0.42*U, 0.06*U, (40,38,52), lw, shade=False, gloss=False)
        d.rectangle([hx-0.75*U, hy-0.48*U, hx+0.75*U, hy-0.38*U], fill=(40,38,52), outline=OL)

def draw_yeti(d, x, y, U, t=0.0, mood='calm', arms='down', carry=False, tear=False):
    lw = max(3, int(U*0.05)); fur = (236,242,252); fur2 = (204,216,240); face = (150,186,220)
    bob = math.sin(t*3)*0.08*U; y = y+bob
    for sg in (-1, 1):
        rr(d, x+sg*1.2*U-0.8*U, y-2.0*U, x+sg*1.2*U+0.8*U, y, 0.5*U, fur2, lw, shade=True, gloss=False)
        ell(d, x+sg*1.2*U-0.95*U, y-0.5*U, x+sg*1.2*U+0.95*U, y+0.25*U, face, lw)
    ell(d, x-2.6*U, y-7.4*U, x+2.6*U, y-1.2*U, fur, lw)
    for j in range(9):
        a = math.pi*(0.15+0.7*j/8); px = x+math.cos(a)*2.6*U; py = y-4.3*U-math.sin(a)*3.1*U
        d.polygon([(px-0.4*U, py), (px+0.4*U, py), (px+math.cos(a)*0.6*U, py-math.sin(a)*0.6*U)], fill=fur)
    d.pieslice([x-2.6*U, y-7.4*U, x+2.6*U, y-1.2*U], -70, 70, fill=fur2)
    ell(d, x-1.4*U, y-5.0*U, x+1.4*U, y-2.0*U, (220,230,248), max(2, lw//2))
    # head
    hx, hy = x, y-8.0*U
    ell(d, hx-1.9*U, hy-1.7*U, hx+1.9*U, hy+1.5*U, fur, lw)
    for j in range(7):
        a = math.pi*(0.1+0.8*j/6); px = hx+math.cos(a)*1.9*U; py = hy-math.sin(a)*1.6*U
        d.polygon([(px-0.35*U, py), (px+0.35*U, py), (px+math.cos(a)*0.55*U, py-math.sin(a)*0.55*U)], fill=fur)
    ell(d, hx-1.3*U, hy-0.9*U, hx+1.3*U, hy+1.25*U, face, max(2, lw//2))
    for sg in (-1, 1):
        cx = hx+sg*0.5*U; cy = hy-0.15*U
        if mood in ('scary',):
            d.ellipse([cx-0.28*U, cy-0.2*U, cx+0.28*U, cy+0.2*U], fill=(255,236,120)); d.ellipse([cx-0.08*U, cy-0.18*U, cx+0.08*U, cy+0.18*U], fill=K)
        elif mood == 'happy':
            d.arc([cx-0.28*U, cy-0.22*U, cx+0.28*U, cy+0.25*U], 200, 340, fill=K, width=lw+2)
            d.ellipse([cx+sg*0.2*U-0.22*U, cy+0.35*U, cx+sg*0.2*U+0.22*U, cy+0.55*U], fill=(240,160,190))
        else:
            d.ellipse([cx-0.2*U, cy-0.24*U, cx+0.2*U, cy+0.24*U], fill=K); d.ellipse([cx-0.12*U, cy-0.18*U, cx-0.02*U, cy-0.06*U], fill=(255,255,255))
        if tear:
            q = (t*1.2+(0.5 if sg > 0 else 0)) % 1
            d.ellipse([cx+sg*0.25*U-0.08*U, cy+0.3*U+q*0.9*U, cx+sg*0.25*U+0.08*U, cy+0.5*U+q*0.9*U], fill=(150,214,255))
    d.ellipse([hx-0.22*U, hy+0.25*U, hx+0.22*U, hy+0.5*U], fill=(70,80,120))
    if mood == 'scary':
        d.chord([hx-0.6*U, hy+0.45*U, hx+0.6*U, hy+1.05*U], 0, 180, fill=(70,30,60))
        for sg in (-1, 1): d.polygon([(hx+sg*0.35*U-0.1*U, hy+0.75*U), (hx+sg*0.35*U+0.1*U, hy+0.75*U), (hx+sg*0.35*U, hy+0.98*U)], fill=(255,255,255))
    else:
        d.arc([hx-0.45*U, hy+0.45*U, hx+0.45*U, hy+0.95*U], 20, 160, fill=K, width=lw)
    # arms
    for sg in (-1, 1):
        if arms == 'up' or carry: base = 2.5+0.1*math.sin(t*3)
        elif arms == 'wave' and sg > 0: base = 2.4+0.4*math.sin(t*8)
        elif arms == 'hug': base = -0.9
        elif arms == 'push': base = 1.4
        else: base = 0.25+0.05*math.sin(t*2+sg)
        ex, ey = capsule(d, x+sg*2.2*U, y-5.8*U, 3.2*U, 1.25*U, sg*base, fur2, lw)
        ell(d, ex-0.6*U, ey-0.55*U, ex+0.6*U, ey+0.6*U, face, lw)
    return (x, y-12.0*U)

def draw_igloo(d, x, y, U):
    lw = max(3, int(U*0.05))
    d.pieslice([x-3*U-lw, y-3*U-lw, x+3*U+lw, y+3*U+lw], 180, 360, fill=OL); d.pieslice([x-3*U, y-3*U, x+3*U, y+3*U], 180, 360, fill=(236,244,255))
    for r_ in (1, 2): d.arc([x-3*U, y-3*U+r_*0.95*U, x+3*U, y+3*U-r_*0.95*U], 180, 360, fill=(190,206,236), width=max(2, lw//2))
    d.pieslice([x-0.9*U, y-1.6*U, x+0.9*U, y+1.6*U], 180, 360, fill=(255,206,130)); d.rectangle([x-0.9*U, y-0.05*U, x+0.9*U, y], fill=(255,206,130))
def draw_footprint(d, x, y, U, big=True):
    s = 1.0 if big else 0.4
    d.ellipse([x-0.45*U*s, y-0.18*U*s, x+0.45*U*s, y+0.22*U*s], fill=(176,196,232))
    for j in range(3): d.ellipse([x+(-0.32+j*0.32)*U*s-0.1*U*s, y-0.36*U*s, x+(-0.32+j*0.32)*U*s+0.1*U*s, y-0.2*U*s], fill=(176,196,232))
def draw_snowpine(d, x, y, U, s=1.0):
    lw = max(3, int(U*0.05))
    rr(d, x-0.25*U*s, y-1.2*U*s, x+0.25*U*s, y, 0.06*U*s, (110,76,52), lw, shade=False, gloss=False)
    for i, (w, h, yy) in enumerate(((2.4, 2.4, -1.0), (1.9, 2.2, -2.4), (1.4, 2.0, -3.7))):
        poly(d, [(x-w*U*s, y+yy*U*s), (x+w*U*s, y+yy*U*s), (x, y+(yy-h)*U*s)], (44,104,92) if i % 2 == 0 else (52,118,100), lw)
        d.polygon([(x, y+(yy-h)*U*s), (x+w*0.5*U*s, y+(yy-h*0.5)*U*s), (x-w*0.5*U*s, y+(yy-h*0.5)*U*s)], fill=(244,248,255))
def draw_snowhouse(d, x, y, U, wall=(200,112,104), warm=True):
    draw_house(d, x, y, U, w=6, h=4.2, wall=wall, roof=(236,242,252), warm=warm)
    d.polygon([(x-3.55*U, y-4.2*U), (x+3.55*U, y-4.2*U), (x+3.2*U, y-3.95*U), (x-3.2*U, y-3.95*U)], fill=(246,250,255))
    for j in range(8): d.polygon([(x-3.0*U+j*0.8*U, y-3.95*U), (x-2.85*U+j*0.8*U, y-3.95*U), (x-2.92*U+j*0.8*U, y-3.4*U)], fill=(220,240,255))
def snow_sky(t, storm=0.0):
    top = lerpc((14,22,60), (60,70,100), storm); bot = lerpc((70,88,150), (150,160,180), storm)
    img = gradient(top, bot).copy(); d = ImageDraw.Draw(img); rng = np.random.default_rng(4)
    if storm < 0.5:
        for i in range(120):
            x = rng.uniform(0, RW); y = rng.uniform(0, RH*0.55); r = rng.uniform(1.2, 3.0)
            d.ellipse([x-r, y-r, x+r, y+r], fill=(255,252,230))
        # aurora
        m = Image.new('L', (RW//4, RH//4), 0); md = ImageDraw.Draw(m)
        for j in range(3):
            pts = [(x/4, (260+j*60+70*math.sin(x*0.006+t*0.5+j))/4) for x in range(0, RW+40, 40)]
            md.line(pts, fill=150-j*30, width=30)
        m = m.filter(ImageFilter.GaussianBlur(8)).resize((RW, RH), Image.BILINEAR)
        img = Image.composite(Image.new('RGB', (RW, RH), (110,240,190)), img, m.point(lambda v: int(v*0.55)))
        d = ImageDraw.Draw(img)
        mx, my = 820, 300; d.ellipse([mx-80, my-80, mx+80, my+80], fill=(250,248,232))
    return img

# ================= SEA / LIGHTHOUSE =================
def sea_sky(t, dark=0.0, glow=0.0):
    top = lerpc((28,28,84), (6,6,20), dark); bot = lerpc((150,110,170), (20,22,48), dark)
    img = gradient(top, bot).copy(); d = ImageDraw.Draw(img); rng = np.random.default_rng(5)
    for i in range(140):
        x = rng.uniform(0, RW); y = rng.uniform(0, RH*0.6); r = rng.uniform(1.2, 3.2)*(0.6+0.8*dark)
        d.ellipse([x-r, y-r, x+r, y+r], fill=(255,252,232))
    mx, my = 230, 360
    d.ellipse([mx-70, my-70, mx+70, my+70], fill=lerpc((250,240,210), (200,200,220), dark))
    if glow > 0:
        img = ImageChops.screen(img, Image.new('RGB', (RW, RH), (int(10*glow), int(60*glow), int(70*glow))))
    return img
def draw_lighthouse(d, x, y, U, on=1.0, t=0.0):
    lw = max(3, int(U*0.05))
    # tapered tower with stripes
    w0, w1, H = 2.4, 1.5, 14.0
    for i in range(7):
        y0 = y-H*U*i/7; y1 = y-H*U*(i+1)/7; a0 = lerp(w0, w1, i/7); a1 = lerp(w0, w1, (i+1)/7)
        c = (236,70,70) if i % 2 == 0 else (250,248,240)
        d.polygon([(x-a0*U, y0), (x+a0*U, y0), (x+a1*U, y1), (x-a1*U, y1)], fill=c)
        d.polygon([(x+a0*0.3*U, y0), (x+a0*U, y0), (x+a1*U, y1), (x+a1*0.3*U, y1)], fill=shd(c, 0.85))
    d.line([(x-w0*U, y), (x-w1*U, y-H*U)], fill=OL, width=lw); d.line([(x+w0*U, y), (x+w1*U, y-H*U)], fill=OL, width=lw)
    rr(d, x-0.5*U, y-2.2*U, x+0.5*U, y, 0.4*U, (96,64,48), lw, shade=False, gloss=False)
    rr(d, x-0.35*U, y-8.0*U, x+0.35*U, y-6.9*U, 0.15*U, (255,214,130) if on > 0.5 else (60,60,90), lw, shade=False, gloss=False)
    top = y-H*U
    rr(d, x-2.1*U, top-0.4*U, x+2.1*U, top+0.1*U, 0.1*U, (60,60,76), lw, shade=False, gloss=False)
    lc = lerpc((40,44,70), (255,244,190), on)
    rr(d, x-1.3*U, top-2.6*U, x+1.3*U, top-0.4*U, 0.15*U, lc, lw, shade=False, gloss=False)
    for k in (-0.45, 0.45): d.line([x+k*U, top-2.6*U, x+k*U, top-0.4*U], fill=OL, width=max(2, lw-1))
    poly(d, [(x-1.7*U, top-2.6*U), (x+1.7*U, top-2.6*U), (x, top-4.4*U)], (220,60,60), lw)
    d.ellipse([x-0.2*U, top-4.8*U, x+0.2*U, top-4.4*U], fill=(60,60,76))
    return (x, top-1.5*U)
def draw_cliff(d, x, y, U, w=14.0, h=4.0, col=(110,96,110), grass=(90,140,96), side=1):
    lw = max(3, int(U*0.05))
    pts = [(x-w/2*U, y-h*U), (x+w/2*U, y-h*U), (x+w/2*U+side*0.0, y+3*U), (x-w/2*U, y+3*U)]
    edge = x+side*w/2*U
    pts = [(x-w/2*U, y-h*U), (x+w/2*U, y-h*U)]
    jag = [(edge+side*0.4*U, y-h*0.6*U), (edge-side*0.2*U, y-h*0.3*U), (edge+side*0.5*U, y+0.2*U), (edge, y+3*U)]
    poly(d, [(x-side*w/2*U, y-h*U), (edge, y-h*U)]+jag+[(x-side*w/2*U, y+3*U)], col, lw)
    d.polygon([(x-side*w/2*U, y-h*U-0.35*U), (edge+side*0.1*U, y-h*U-0.35*U), (edge+side*0.1*U, y-h*U+0.25*U), (x-side*w/2*U, y-h*U+0.25*U)], fill=grass, outline=OL)
def draw_wave(d, x, y, U, t=0.0, L=40.0, col=(40,60,110), crest=(160,190,230), ph=0.0):
    pts = [(x-L/2*U+i*L*U/40, y+0.25*U*math.sin(i*0.9+t*2+ph)) for i in range(41)]
    d.line(pts, fill=crest, width=max(2, int(U*0.08)), joint="curve")
def draw_whale(d, x, y, U, t=0.0, glow=1.0, baby=False, mood='sad', rise=1.0):
    lw = max(3, int(U*0.05)); s = 0.38 if baby else 1.0; U2 = U*s
    body = lerpc((40,80,120), (120,230,240), glow); belly = lerpc((60,100,140), (210,252,255), glow)
    tail = math.sin(t*2)*0.3
    # tail
    tx, ty = x+6.0*U2, y-1.5*U2+math.sin(t*2)*0.5*U2
    poly(d, [(x+4.4*U2, y-1.0*U2), (tx, ty), (tx+1.6*U2, ty-1.6*U2+tail*U2), (tx+0.6*U2, ty), (tx+1.8*U2, ty+1.2*U2+tail*U2)], body, lw)
    ell(d, x-5.0*U2, y-3.4*U2, x+5.0*U2, y+1.0*U2, body, lw)
    d.chord([x-4.6*U2, y-1.8*U2, x+4.2*U2, y+1.0*U2], 0, 180, fill=belly)
    for j in range(5): d.line([x-3.0*U2+j*0.7*U2, y-0.2*U2, x-2.7*U2+j*0.7*U2, y+0.7*U2], fill=shd(belly, 0.85), width=max(2, lw//2))
    for k in range(7):
        a = k*0.9+t*0.7; d.ellipse([x+math.cos(a)*3.5*U2-0.12*U2, y-1.8*U2+math.sin(a)*1.0*U2-0.12*U2, x+math.cos(a)*3.5*U2+0.12*U2, y-1.8*U2+math.sin(a)*1.0*U2+0.12*U2], fill=lerpc(body, (255,255,255), 0.6))
    ex, ey = x-3.2*U2, y-1.6*U2
    if mood == 'happy': d.arc([ex-0.4*U2, ey-0.3*U2, ex+0.4*U2, ey+0.35*U2], 200, 340, fill=K, width=lw+1)
    else:
        d.ellipse([ex-0.3*U2, ey-0.35*U2, ex+0.3*U2, ey+0.35*U2], fill=K); d.ellipse([ex-0.18*U2, ey-0.25*U2, ex-0.04*U2, ey-0.1*U2], fill=(255,255,255))
        if mood == 'sad': d.line([ex-0.45*U2, ey-0.6*U2, ex+0.35*U2, ey-0.45*U2], fill=K, width=lw)
    d.arc([x-4.8*U2, y-1.2*U2, x-3.4*U2, y-0.3*U2], 10, 120, fill=K, width=lw)
    poly(d, [(x-1.0*U2, y-0.2*U2), (x+0.6*U2, y+0.6*U2), (x-0.4*U2, y+1.6*U2)], shd(body, 0.85), lw)
def draw_keeper(d, x, y, U, t=0.0, anim='idle', mood='calm', back=False):
    hands = draw_char(d, x, y, U, shirt=(52,70,110), pants=(50,46,60), anim=anim, mood=mood, t=t, phase=0.7, hat='cap', hatcol=(40,48,80), hair=(210,210,220), back=back, fx=1)
    if not back:
        hcy = y-2.55*U; ey = hcy-0.02*U
        d.chord([x-0.48*U, ey+0.05*U, x+0.48*U, ey+0.75*U], 0, 180, fill=(232,232,240), outline=OL)
        d.ellipse([x-0.12*U, ey+0.06*U, x+0.12*U, ey+0.22*U], fill=(240,150,140))
    return hands
def draw_lever(d, x, y, U, on=1.0):
    lw = max(3, int(U*0.06))
    rr(d, x-0.9*U, y-2.2*U, x+0.9*U, y, 0.15*U, (120,120,140), lw)
    a = lerp(-0.7, 0.7, 1-on)
    ex, ey = capsule(d, x, y-1.1*U, 1.6*U, 0.22*U, math.pi+a, (80,80,96), lw)
    ell(d, ex-0.32*U, ey-0.32*U, ex+0.32*U, ey+0.32*U, (220,60,60), lw)
    d.ellipse([x-0.3*U, y-1.9*U, x-0.05*U, y-1.65*U], fill=(80,230,120) if on > 0.5 else (60,80,60))
    d.ellipse([x+0.05*U, y-1.9*U, x+0.3*U, y-1.65*U], fill=(80,60,60) if on > 0.5 else (240,70,70))
def draw_stairs(d, x, y, U, n=8):
    lw = max(3, int(U*0.05))
    for i in range(n):
        rr(d, x-2.0*U+i*0.6*U, y-(i+1)*0.55*U, x+0.2*U+i*0.6*U, y-i*0.55*U, 0.05*U, (150,110,80), lw, shade=False, gloss=False)
def draw_boat(d, x, y, U, t=0.0):
    lw = max(3, int(U*0.05)); y = y+math.sin(t*2)*0.15*U
    poly(d, [(x-2.0*U, y-0.8*U), (x+2.0*U, y-0.8*U), (x+1.4*U, y), (x-1.4*U, y)], (200,90,70), lw)
    d.line([x, y-0.8*U, x, y-4*U], fill=OL, width=lw)
    poly(d, [(x+0.1*U, y-4*U), (x+0.1*U, y-1.1*U), (x+1.8*U, y-1.1*U)], (250,246,236), lw)

# ================= SUMMER / ICE CREAM =================
def summer_sky(t, sunny=1.0):
    img = gradient((90,170,240), (200,232,255)).copy(); d = ImageDraw.Draw(img)
    sx, sy = 850, 260
    for r, c in ((150, (255,250,200)), (110, (255,240,150)), (85, (255,226,100))): d.ellipse([sx-r, sy-r, sx+r, sy+r], fill=c)
    rng = np.random.default_rng(3)
    for i in range(6):
        cx = ((rng.uniform(0, RW)+t*18*(0.5+rng.random())) % (RW+500))-250; cy = rng.uniform(120, 760); sc = rng.uniform(26, 40)
        for ox, oy, rx, ry in ((0, 0, 5.5, 1.6), (-3, -1.2, 3.4, 2.2), (1.5, -1.8, 3.6, 2.6), (4, -0.6, 3, 1.6)):
            d.ellipse([cx+(ox-rx)*sc, cy+(oy-ry)*sc, cx+(ox+rx)*sc, cy+(oy+ry)*sc], fill=(255,255,255))
        d.ellipse([cx-5*sc, cy+0.3*sc, cx+5*sc, cy+1.6*sc], fill=(226,236,250))
    return img
def draw_truck(d, x, y, U, t=0.0, fx=1, door=0.0, bounce=0.0, music=False):
    lw = max(3, int(U*0.06)); y = y-abs(math.sin(t*14))*bounce*U
    W = 7.0; H = 4.6
    x0 = x-W/2*U; x1 = x+W/2*U
    rr(d, x0, y-H*U, x1, y-0.9*U, 0.4*U, (252,246,236), lw)
    d.rectangle([x0+lw, y-1.9*U, x1-lw, y-1.3*U], fill=(250,150,190))
    cab = x1 if fx > 0 else x0
    cx0, cx1 = (x1-0.2*U, x1+2.0*U) if fx > 0 else (x0-2.0*U, x0+0.2*U)
    rr(d, cx0, y-3.3*U, cx1, y-0.9*U, 0.5*U, (250,150,190), lw)
    wx0, wx1 = (cx0+0.4*U, cx1-0.3*U)
    rr(d, wx0, y-3.0*U, wx1, y-2.0*U, 0.25*U, (40,44,70) if door < 0.5 else (170,220,250), lw, shade=False, gloss=False)
    # serving window
    rr(d, x-2.0*U, y-3.9*U, x+2.0*U, y-2.2*U, 0.2*U, (60,52,74) if door <= 0 else (255,220,150), lw, shade=False, gloss=False)
    for k in range(6):
        c = (250,150,190) if k % 2 == 0 else (255,255,255)
        d.polygon([(x-2.4*U+k*0.8*U, y-4.2*U), (x-2.4*U+(k+1)*0.8*U, y-4.2*U), (x-2.4*U+(k+0.5)*0.8*U, y-3.6*U)], fill=c, outline=OL)
    # giant cone on roof
    cx = x; cy = y-H*U
    poly(d, [(cx-0.8*U, cy-0.1*U), (cx+0.8*U, cy-0.1*U), (cx, cy+1.6*U-3.2*U+3.0*U)], (226,170,96), lw) if False else None
    poly(d, [(cx-0.75*U, cy-1.2*U), (cx+0.75*U, cy-1.2*U), (cx, cy+0.2*U)], (226,170,96), lw)
    ell(d, cx-0.95*U, cy-2.6*U, cx+0.95*U, cy-1.0*U, (250,170,200), lw)
    ell(d, cx-0.6*U, cy-3.3*U, cx+0.6*U, cy-2.2*U, (250,246,230), lw)
    d.ellipse([cx-0.18*U, cy-3.65*U, cx+0.18*U, cy-3.3*U], fill=(220,40,60), outline=OL)
    for sg in (-1, 1):
        wx = x+sg*2.4*U+(1.0*U if fx > 0 else -1.0*U)*(0)
        ell(d, wx-0.85*U, y-0.85*U, wx+0.85*U, y+0.85*U, (50,46,60), lw)
        d.ellipse([wx-0.35*U, y-0.35*U, wx+0.35*U, y+0.35*U], fill=(200,200,210))
    ell(d, cab+fx*1.5*U-0.6*U, y-0.85*U, cab+fx*1.5*U+0.6*U, y+0.6*U, (50,46,60), lw)
    if music:
        for j in range(3):
            q = (t*0.8+j*0.33) % 1
            nx = x-2.5*U+j*1.5*U+math.sin(t*3+j)*0.3*U; ny = y-5.2*U-q*3.0*U
            d.ellipse([nx-0.25*U, ny-0.18*U, nx+0.25*U, ny+0.18*U], fill=(60,40,80)); d.line([nx+0.22*U, ny, nx+0.22*U, ny-0.8*U], fill=(60,40,80), width=max(2, lw-1))
def draw_dragon(d, x, y, U, t=0.0, mood='happy', mouth=0.0, fire=0.0, smoke=0.0, cone=False, wing=1.0):
    lw = max(3, int(U*0.06)); g = (110,200,120); g2 = (80,160,96); belly = (250,226,150)
    bob = math.sin(t*4)*0.08*U; y = y+bob
    # tail
    capsule(d, x+0.7*U, y-0.6*U, 1.4*U, 0.4*U, 2.2+0.3*math.sin(t*3), g2, lw)
    # wings
    fl = math.sin(t*10)*0.4*wing
    for sg in (-1, 1):
        poly(d, [(x+sg*0.4*U, y-1.9*U), (x+sg*1.9*U, y-2.8*U-fl*U), (x+sg*1.6*U, y-1.6*U), (x+sg*1.2*U, y-1.9*U)], (240,150,90), lw)
    ell(d, x-0.85*U, y-2.0*U, x+0.85*U, y, g, lw)
    d.ellipse([x-0.5*U, y-1.5*U, x+0.5*U, y-0.1*U], fill=belly)
    for sg in (-1, 1): ell(d, x+sg*0.45*U-0.25*U, y-0.25*U, x+sg*0.45*U+0.25*U, y+0.15*U, g2, lw)
    hx, hy = x, y-2.7*U
    ell(d, hx-0.95*U, hy-0.85*U, hx+0.95*U, hy+0.75*U, g, lw)
    for sg in (-1, 1): poly(d, [(hx+sg*0.4*U, hy-0.7*U), (hx+sg*0.65*U, hy-1.35*U), (hx+sg*0.8*U, hy-0.55*U)], (250,226,150), max(2, lw-1))
    for j in range(3): d.polygon([(hx-0.15*U, hy-0.8*U+j*0.0), (hx+0.15*U, hy-0.8*U), (hx, hy-1.15*U)], fill=(240,150,90))
    for sg in (-1, 1):
        cx = hx+sg*0.36*U; cy = hy-0.15*U
        if mood == 'happy':
            d.arc([cx-0.2*U, cy-0.15*U, cx+0.2*U, cy+0.2*U], 200, 340, fill=K, width=lw)
            d.ellipse([cx+sg*0.12*U-0.14*U, cy+0.22*U, cx+sg*0.12*U+0.14*U, cy+0.34*U], fill=(250,140,160))
        elif mood == 'sad':
            d.ellipse([cx-0.13*U, cy-0.1*U, cx+0.13*U, cy+0.2*U], fill=K); d.line([cx-0.22*U, cy-0.28*U+sg*0.06*U, cx+0.22*U, cy-0.28*U-sg*0.06*U], fill=K, width=lw)
            q = (t*1.2+(0.5 if sg > 0 else 0)) % 1; d.ellipse([cx-0.05*U, cy+0.25*U+q*0.5*U, cx+0.07*U, cy+0.4*U+q*0.5*U], fill=(130,205,255))
        elif mood == 'shock':
            d.ellipse([cx-0.17*U, cy-0.2*U, cx+0.17*U, cy+0.2*U], fill=(255,255,255), outline=OL); d.ellipse([cx-0.07*U, cy-0.08*U, cx+0.07*U, cy+0.1*U], fill=K)
        else:
            d.ellipse([cx-0.13*U, cy-0.15*U, cx+0.13*U, cy+0.18*U], fill=K); d.ellipse([cx-0.08*U, cy-0.11*U, cx-0.01*U, cy-0.03*U], fill=(255,255,255))
    for sg in (-1, 1): d.ellipse([hx+sg*0.15*U-0.05*U, hy+0.25*U, hx+sg*0.15*U+0.05*U, hy+0.33*U], fill=K)
    if mouth > 0: d.chord([hx-0.35*U, hy+0.3*U, hx+0.35*U, hy+(0.4+0.4*mouth)*U], 0, 180, fill=(140,40,60), outline=OL)
    else: d.arc([hx-0.3*U, hy+0.25*U, hx+0.3*U, hy+0.6*U], 20, 160, fill=K, width=lw)
    if fire > 0:
        for i, (ox, h, c) in enumerate(((-0.15, 1.0, (255,120,40)), (0.15, 1.2, (255,90,30)), (0.0, 0.7, (255,220,100)))):
            fl2 = 1+0.25*math.sin(t*20+i)
            d.polygon([(hx+ox*U-0.22*U, hy+0.5*U), (hx+ox*U+0.22*U, hy+0.5*U), (hx+ox*U+(-1.4*fire*fl2*h)*U, hy+0.9*U)], fill=c)
    if smoke > 0:
        for sg in (-1, 1):
            for j in range(3):
                q = (t*0.9+j*0.33) % 1; r = (0.15+q*0.4)*U
                d.ellipse([hx+sg*(0.95+q*0.6)*U-r, hy-0.4*U-q*1.4*U-r, hx+sg*(0.95+q*0.6)*U+r, hy-0.4*U-q*1.4*U+r], fill=(236,236,244), outline=(180,180,200))
    if cone: draw_cone(d, hx+1.0*U, hy+0.8*U, U*0.8)
def draw_cone(d, x, y, U, flavor=(250,170,200), melt=0.0):
    lw = max(2, int(U*0.06))
    poly(d, [(x-0.5*U, y-0.3*U), (x+0.5*U, y-0.3*U), (x, y+1.2*U)], (226,170,96), lw)
    for k in (-0.2, 0.15): d.line([x+k*U-0.2*U, y-0.25*U, x+k*U+0.25*U, y+0.5*U], fill=(190,130,70), width=max(2, lw//2))
    ell(d, x-0.6*U, y-1.2*U, x+0.6*U, y-0.1*U, flavor, lw)
    if melt > 0:
        for k in (-0.35, 0.05, 0.35): d.rounded_rectangle([x+k*U-0.1*U, y-0.3*U, x+k*U+0.1*U, y+(0.1+melt*0.9)*U], 0.1*U, fill=flavor)
        d.ellipse([x-0.8*U, y+1.2*U+melt*0.6*U, x+0.8*U, y+1.5*U+melt*0.6*U], fill=flavor) if melt > 0.6 else None
    else:
        d.ellipse([x-0.3*U, y-1.0*U, x-0.05*U, y-0.75*U], fill=lit(flavor, 1.2))
        for j, c in enumerate(((255,90,90), (90,180,255), (255,230,80), (120,220,120))):
            d.rectangle([x-0.35*U+j*0.22*U, y-0.95*U+(j % 2)*0.2*U, x-0.27*U+j*0.22*U, y-0.85*U+(j % 2)*0.2*U], fill=c)
def draw_bush2(d, x, y, U, col=(80,170,90)):
    lw = max(3, int(U*0.05))
    for ox, r in ((-0.7, 0.7), (0.7, 0.7), (0, 0.9)): ell(d, x+(ox-r)*U, y-2*r*U, x+(ox+r)*U, y, col, lw)
def draw_sumtree(d, x, y, U, s=1.0, col=(90,180,90)):
    lw = max(3, int(U*0.05))
    rr(d, x-0.3*U*s, y-2.6*U*s, x+0.3*U*s, y, 0.1*U*s, (120,84,56), lw)
    for ox, oy, r, c in ((-0.9, -3.4, 1.2, shd(col, 0.92)), (0.9, -3.4, 1.2, shd(col, 0.85)), (0, -4.4, 1.4, col)): ell(d, x+(ox-r)*U*s, y+(oy-r)*U*s, x+(ox+r)*U*s, y+(oy+r)*U*s, c, lw)
def draw_sprinkler(d, x, y, U, t=0.0):
    for j in range(8):
        a = -2.6+j*0.3; q = (t*1.3+j*0.12) % 1
        d.ellipse([x+math.cos(a)*q*3*U-0.08*U, y-q*2.2*U+q*q*2.6*U-0.08*U, x+math.cos(a)*q*3*U+0.08*U, y-q*2.2*U+q*q*2.6*U+0.08*U], fill=(190,230,255))
def draw_heart(d, x, y, U, size=0.25, col=(255,90,140)): heart(d, x, y, size*U, col)
