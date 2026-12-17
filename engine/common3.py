import math, sys, subprocess, pickle, re, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
ENGINE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(ENGINE)
sys.path.insert(0, ENGINE); sys.path.insert(0, os.path.join(ROOT, 'stories'))
from eng import *
from props3 import *

SR = 44100; KS = 24000; VSTART = 0.25; V3 = os.environ.get('BLIPZ_WORK', '/home/claude/blipz-work'); os.makedirs(V3, exist_ok=True)
GR['snow'] = ((210,222,255), (140,150,210), 0.35, 1.1, 1.06, 0.3)
GR['sea'] = ((200,210,255), (120,110,190), 0.35, 1.12, 1.06, 0.34)
GR['sum'] = ((255,250,236), (236,236,255), 0.2, 1.14, 1.05, 0.16)
GR['warmin'] = ((255,230,200), (200,160,150), 0.35, 1.08, 1.05, 0.3)

def durations(name, n, mins):
    out = []
    for i in range(n):
        x, segs, y = pickle.load(open(f"{V3}/{name}_line{i}.pkl", "rb"))
        out.append(round(max(len(y)/SR+0.6, mins[i] if i < len(mins) else 0), 2))
    return out

# ---------- sprite wrappers ----------
def _char(d, x, y, k, s=1.0, **kw): draw_char(d, x, y, k*s, **kw)
def _tag(d, x, y, k, text="", s=1.0, col=(255,246,214)): nametag(d, x, y, k*s, text, col)
def _dot(d, x, y, k, size=0.06, col=(255,255,255)): d.ellipse([x-size*k, y-size*k, x+size*k, y+size*k], fill=col)
def _star(d, x, y, k, r=0.12, col=(220,244,255)): star4(d, x, y, r*k, col)
def _heart(d, x, y, k, size=0.22, col=(255,90,140)): heart(d, x, y, size*k, col)
def _big(d, x, y, k, text="", s=1.0, col=(255,236,140)):
    d.text((x, y), text, font=F(1.0*k*s), fill=col, anchor="mm", stroke_width=max(3, int(k*0.14*s)), stroke_fill=(40,24,60))
def _fn(fn):
    def w(d, x, y, k, s=1.0, **kw): fn(d, x, y, k*s, **kw)
    return w

def kid(S, pos, t, s=1.0, tag=None, tagcol=(255,246,214), shadow=True, **kw):
    if shadow and pos[1] < 0.6: S.shadow((pos[0], 0, pos[2]), 0.85*s)
    kw.setdefault('pants', (60,66,96))
    S.add(pos, _char, s=s, t=t, **kw)
    if tag: S.add((pos[0], pos[1]+3.75*s, pos[2]+0.02), _tag, text=tag, s=0.95*s, col=tagcol)
def hands(pos, s, anim='cheer', fx=1):
    x, y, z = pos
    if anim in ('cheer', 'lift'): return (x-1.0*s, y+3.75*s, z+0.06), (x+1.0*s, y+3.75*s, z+0.06)
    if anim == 'hands': return (x-1.6*s, y+1.85*s, z+0.06), (x+1.6*s, y+1.85*s, z+0.06)
    if anim in ('reach', 'point'): return (x-0.8*s, y+0.95*s, z+0.06), (x+fx*1.76*s, y+1.92*s, z+0.06)
    return (x-0.8*s, y+0.95*s, z+0.06), (x+0.8*s, y+0.95*s, z+0.06)
def sparkle(S, pos, age, col=(190,236,255)):
    if 0 < age < 1.0:
        for k in range(16):
            a = 2*math.pi*k/16; r = age*2.4
            S.add((pos[0]+math.cos(a)*r, pos[1]+math.sin(a)*r*0.9, pos[2]), _dot, size=0.1*(1-age)+0.02, col=col)
        S.glow(pos, 3+age*3, col, max(0.0, 0.9-age))
def hearts(S, x, y, z, t, n=5, spread=1.3):
    for k in range(n): S.add((x-spread*(n-1)/2+k*spread, y+((t*1.3+k*0.35) % 1.5), z), _heart, size=0.22)
def snowfall(S, t, n=90, x0=-12, x1=12, wind=0.0, speed=1.4):
    rng = np.random.default_rng(9)
    for i in range(n):
        x = rng.uniform(x0, x1)+0.4*math.sin(t*1.3+i)+((t*wind*6) % 24 if wind else 0); z = rng.uniform(-6, 9); ph = rng.uniform(0, 10)
        if wind: x = ((x-x0) % (x1-x0))+x0
        S.add((x, 10-((t*speed*(1+wind)+ph) % 10), z), _dot, size=0.07+0.03*wind, col=(255,255,255))

# ---------- poll overlay ----------
def poll(img, t, labels=("YES", "NO"), cols=((70,200,100), (235,75,75)), y=1010):
    d = ImageDraw.Draw(img); pulse = 1+0.04*math.sin(t*8); f = F(54)
    for i, (lab, col) in enumerate(zip(labels, cols)):
        x0 = 70+i*315; g = (pulse-1)*260
        d.rounded_rectangle([x0-g, y, x0+275+g, y+108], radius=34, fill=col, outline="black", width=6)
        d.rounded_rectangle([x0+14, y+8, x0+261, y+40], radius=16, fill=tuple(min(255, c+55) for c in col))
        d.text((x0+137, y+56), lab, font=f, fill="white", anchor="mm", stroke_width=6, stroke_fill="black")
    d.text((OW/2, y+160), "Comment below!  Follow for part 2", font=F(30), fill="white", anchor="mm", stroke_width=6, stroke_fill="black")
def chips(img, t, items, y0=1000):
    d = ImageDraw.Draw(img); f = F(30)
    for i, (lab, col) in enumerate(items):
        c = i % 2; r = i//2; x0 = 70+c*300; yy = y0+r*70
        pop = min(1.0, max(0.0, (t-0.8-i*0.09)/0.18))
        if pop <= 0: continue
        w = 280*ease(pop)
        d.rounded_rectangle([x0, yy, x0+w, yy+58], 18, fill=col, outline=(30,24,40), width=4)
        if pop >= 1: d.text((x0+140, yy+29), lab, font=f, fill=(30,24,40), anchor="mm")
    if t > 1.6: d.text((OW/2, 1262), "Comment yours!", font=F(30), fill=(255,255,255), anchor="mm", stroke_width=6, stroke_fill=(20,16,30))

# ---------- beam / post ----------
def apply_beam(S, img, beam):
    if not beam: return img
    pos, ang, strength = beam
    x, y, z, k = S.P(pos)
    if z <= 0.6 or strength <= 0.01: return img
    m = Image.new('L', (RW//4, RH//4), 0); md = ImageDraw.Draw(m)
    L = 2600; w = 0.16
    md.polygon([(x/4, y/4), ((x+math.cos(ang-w)*L)/4, (y+math.sin(ang-w)*L*0.35)/4), ((x+math.cos(ang+w)*L)/4, (y+math.sin(ang+w)*L*0.35)/4)], fill=int(170*strength))
    md.ellipse([x/4-30, y/4-30, x/4+30, y/4+30], fill=int(255*strength))
    m = m.filter(ImageFilter.GaussianBlur(6)).resize((RW, RH), Image.BILINEAR)
    return ImageChops.screen(img, Image.merge('RGB', (m, m.point(lambda v: int(v*0.95)), m.point(lambda v: int(v*0.75)))))

def render_video(mod, si, out):
    nf = int(round(mod.DUR[si]*FPS))
    pr = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "15", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for fi in range(nf): pr.stdin.write(mod.frame(si, fi/FPS, fi/nf).tobytes())
    pr.stdin.close(); pr.wait()
def frame_generic(mod, si, t, p):
    S, skyimg, grade = mod.build(si, t, p)
    img = S.render(skyimg, blur_bg=True)
    img = apply_beam(S, img, getattr(S, 'beam', None))
    return post(img.resize((OW, OH), Image.LANCZOS), grade)
def test_sheet(mod, pts, path):
    tiles = [mod.frame(si, tt, tt/mod.DUR[si]).resize((220, 391)) for si, tt in pts]
    cols = 7; rows = (len(tiles)+cols-1)//cols
    sh = Image.new("RGB", (220*cols, 391*rows), "white")
    for i, im in enumerate(tiles): sh.paste(im, ((i % cols)*220, (i//cols)*391))
    sh.save(path)

# ---------- captions ----------
def syl(w):
    w = re.sub(r'[^a-z]', '', w.lower())
    if not w: return 1
    n = len(re.findall(r'[aeiouy]+', w))
    if w.endswith('e') and not w.endswith(('le', 'ee')) and n > 1: n -= 1
    return max(1, n)
def word_times(mod, i):
    x, segs, y = pickle.load(open(f"{V3}/{mod.NAME}_line{i}.pkl", "rb"))
    st_ = mod.START[i]+VSTART; st_ = min(st_, mod.START[i]+mod.DUR[i]-0.08-len(y)/SR); off = st_-mod.START[i]
    fr = int(0.01*KS); nn = len(x)//fr
    e = np.array([np.sqrt(np.mean(x[k*fr:(k+1)*fr]**2)) for k in range(nn)]); e = np.convolve(e, np.ones(3)/3, mode='same')
    words = []; times = []; disp = mod.CAPS[i].split()
    for (a, b, _, s) in segs:
        ws = s.split(); a2, b2 = a+0.03, b-0.06
        wt = [syl(w)+0.5+(0.35 if w.endswith(',') else 0.0) for w in ws]
        cum = np.concatenate([[0], np.cumsum(wt)])/sum(wt); tb = [a2+(b2-a2)*c for c in cum]
        for k in range(1, len(ws)):
            lo = max(0, int((tb[k]-0.06)/0.01)); hi = min(nn-1, int((tb[k]+0.06)/0.01)+1)
            if hi > lo:
                cand = (lo+int(np.argmin(e[lo:hi])))*0.01
                if cand >= tb[k-1]+0.14 and cand <= tb[k+1]-0.12: tb[k] = cand
        for k, w in enumerate(ws): times.append(off+tb[k]-0.03); words.append(w)
    if len(disp) == len(words): words = disp
    return words, times
def caption(img, words, times, t, hot):
    d = ImageDraw.Draw(img); f = F(66); lines = []; cur = []
    for w in words:
        if cur and f.getlength(" ".join(cur+[w])) > OW-90: lines.append(cur); cur = [w]
        else: cur.append(w)
    lines.append(cur)
    shown = [k for k in range(len(words)) if t >= times[k]]; curi = shown[-1] if shown else -1
    lh = 84; y0 = 880-(len(lines)-1)*lh/2; idx = 0
    for li, ln in enumerate(lines):
        lw = f.getlength(" ".join(ln)); x = OW/2-lw/2; y = y0+li*lh
        for w in ln:
            ww = f.getlength(w); sp = f.getlength(" ")
            if idx in shown:
                key = re.sub(r"[^A-Za-z'-]", '', w).lower()
                col = (255,228,50) if (idx == curi or key in hot) else (255,255,255)
                pop = 1+0.28*max(0, 1-(t-times[idx])/0.14) if idx == curi else 1.0
                d.text((x+ww/2, y), w, font=F(66*pop), fill=col, anchor="mm", stroke_width=9, stroke_fill="black")
            x += ww+sp; idx += 1
def overlay(mod, si):
    words, times = word_times(mod, si)
    src = f"{V3}/{mod.NAME}_seg{si}.mp4"; dst = f"{V3}/{mod.NAME}_cap{si}.mp4"
    rd = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    wr = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", dst], stdin=subprocess.PIPE)
    fb = OW*OH*3; k = 0
    while True:
        buf = rd.stdout.read(fb)
        if len(buf) < fb: break
        img = Image.frombytes("RGB", (OW, OH), buf); t = k/FPS
        caption(img, words, times, t, mod.HOT)
        if si == len(mod.DUR)-1: mod.ending(img, t)
        wr.stdin.write(img.tobytes()); k += 1
    wr.stdin.close(); wr.wait(); rd.wait()

# ---------- audio ----------
class Audio:
    def __init__(self, mod, seed=7):
        self.mod = mod; self.total = sum(mod.DUR); self.n = int(self.total*SR)
        self.mus = np.zeros(self.n); self.sfx = np.zeros(self.n); self.rng = np.random.default_rng(seed)
    def put(self, buf, sig, at):
        i = int(at*SR)
        if i < 0 or i >= self.n: return
        j = min(self.n, i+len(sig)); buf[i:j] += sig[:j-i]
def ar(d): return np.arange(int(d*SR))/SR
from scipy.signal import lfilter
def lp(x, fc): a = np.exp(-2*np.pi*fc/SR); return lfilter([1-a], [1, -a], x)
def hp(x, fc): return x-lp(x, fc)
def pluck(f, d, v):
    k = ar(d); s = np.sin(2*np.pi*f*k)+0.5*np.sin(4*np.pi*f*k)*np.exp(-k*12)+0.2*np.sin(6*np.pi*f*k)*np.exp(-k*18)
    return s*np.exp(-k*6.5)*np.minimum(1, k*400)*v
def bell(f, d, v):
    k = ar(d); s = np.sin(2*np.pi*f*k)+0.4*np.sin(2*np.pi*f*2.76*k)*np.exp(-k*5)+0.25*np.sin(2*np.pi*f*5.4*k)*np.exp(-k*9)
    return s*np.exp(-k*3.2)*np.minimum(1, k*500)*v
def sub(f, d, v):
    k = ar(d); return np.tanh(np.sin(2*np.pi*f*k)*1.5)*np.exp(-k*4.2)*np.minimum(1, k*300)*v
def pad(f, d, v):
    k = ar(d); o = np.zeros(len(k))
    for det in (-0.006, 0, 0.006): o += 2*((f*(1+det)*k) % 1.0)-1
    return lp(o, 2000)/3*np.minimum(1, k*3)*np.minimum(1, (d-k)*3)*v
def noise(rng, d): return rng.standard_normal(int(d*SR))
def groove(A, a0, a1, scale, roots, bpm, pats, v=0.11, drums=True, sub_v=0.26):
    beat = 60/bpm; st = beat/4; b = 0; t0 = a0; rng = A.rng
    while t0 < a1-0.05:
        c = b % len(roots)
        for s_ in (0, 6, 8, 14):
            if t0+s_*st < a1: A.put(A.mus, sub(roots[c], beat*0.8, sub_v), t0+s_*st)
        if drums:
            for s_ in range(0, 16, 2):
                if t0+s_*st < a1:
                    k = ar(0.04); A.put(A.mus, hp(rng.standard_normal(len(k)), 6500)*np.exp(-k*90)*0.04, t0+s_*st)
            for s_ in (4, 12):
                if t0+s_*st < a1:
                    k = ar(0.12); A.put(A.mus, hp(rng.standard_normal(len(k)), 1300)*np.exp(-k*28)*0.11, t0+s_*st)
            for s_ in (0, 8):
                if t0+s_*st < a1:
                    k = ar(0.2); ph = 2*np.pi*np.cumsum(55+90*np.exp(-k*28))/SR; A.put(A.mus, np.sin(ph)*np.exp(-k*14)*0.3, t0+s_*st)
        pat = pats[c % len(pats)]
        for i, ix in enumerate(pat):
            if ix >= 0 and t0+i*st < a1: A.put(A.mus, pluck(scale[ix], 0.35, v), t0+i*st)
        b += 1; t0 += beat*4
def tension(A, a0, a1, f0=73.4, v=0.15):
    k = ar(a1-a0)
    dr = 0.5*np.sin(2*np.pi*f0*k)+0.3*np.sin(2*np.pi*f0*1.5*k+0.6*np.sin(k*0.8))+0.18*np.sin(2*np.pi*f0*1.06*k)
    dr *= np.minimum(1, k*2)*np.minimum(1, (a1-a0-k)*2)*(0.75+0.25*np.sin(k*3)); A.put(A.mus, dr*v, a0)
def whoosh(A, at, v=0.45): k = ar(0.35); A.put(A.sfx, lp(A.rng.standard_normal(len(k)), 2500)*v*np.sin(np.pi*k/0.35)**2, at)
def ding(A, at, f=1046, v=0.22): k = ar(0.6); A.put(A.sfx, np.sin(2*np.pi*f*k)*v*np.exp(-k*6)+np.sin(2*np.pi*f*1.5*k)*v*0.5*np.exp(-k*8), at)
def thud(A, at, v=0.6): k = ar(0.5); A.put(A.sfx, lp(A.rng.standard_normal(len(k)), 160)*np.exp(-k*8)*v+np.sin(2*np.pi*(50*np.exp(-k*3))*k)*np.exp(-k*6)*v*0.8, at)
def cheer(A, at, d): k = ar(d); A.put(A.sfx, lp(hp(A.rng.standard_normal(len(k)), 500), 2600)*np.minimum(1, k*6)*np.minimum(1, (d-k)*3)*(0.6+0.4*np.sin(k*11))*0.25, at)
def riser(A, at, d, v=0.3): k = ar(d); A.put(A.sfx, lp(hp(A.rng.standard_normal(len(k)), 600), 6000)*(k/d)**1.6*v, at)
def pop(A, at, v=0.3): k = ar(0.25); A.put(A.sfx, np.sin(2*np.pi*(900*np.exp(-k*9))*k)*np.exp(-k*14)*v, at)
def finish_audio(A, outpath):
    mod = A.mod; voice = np.zeros(A.n)
    for i in range(len(mod.DUR)):
        x, segs, y = pickle.load(open(f"{V3}/{mod.NAME}_line{i}.pkl", "rb"))
        st_ = mod.START[i]+VSTART; st_ = min(st_, mod.START[i]+mod.DUR[i]-0.08-len(y)/SR)
        A.put(voice, y, st_)
    for s_ in mod.START[1:]: whoosh(A, max(0, s_-0.15), 0.4)
    mus = lp(A.mus, 9500); fo = int(1.0*SR); mus[-fo:] *= np.linspace(1, 0, fo); mus = mus/max(1e-6, np.max(np.abs(mus)))*0.8
    env = np.clip(np.convolve(np.abs(voice), np.ones(int(0.12*SR))/int(0.12*SR), mode='same')/0.12, 0, 1)
    mix = mus*0.42*(1-0.4*env)+A.sfx*0.32+voice*1.15
    mix = np.tanh(mix*1.1)/np.tanh(1.1); mix = mix/np.max(np.abs(mix))*0.9
    import wave
    with wave.open(outpath, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())

def main(mod):
    cmd = sys.argv[1]
    if cmd == 'test': test_sheet(mod, mod.TESTPTS, sys.argv[2])
    elif cmd == 'render':
        for si in map(int, sys.argv[2:]): render_video(mod, si, f"{V3}/{mod.NAME}_seg{si}.mp4")
    elif cmd == 'caps':
        for si in map(int, sys.argv[2:]): overlay(mod, si)
    elif cmd == 'audio': mod.audio(); print("audio", sum(mod.DUR))
    elif cmd == 'dur': print(mod.DUR, sum(mod.DUR))
