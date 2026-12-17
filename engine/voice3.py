import sherpa_onnx, wave, numpy as np, re, subprocess, pyworld as pw, pickle, json, sys
from scipy.signal import medfilt
from scipy.ndimage import gaussian_filter1d

import os
import importlib
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT,'stories'))
NAME=os.environ['VNAME']
SCRIPT=importlib.import_module(NAME+'_script').SCRIPT
CAPS=[l for l,_ in SCRIPT]
EMO=[e for _,e in SCRIPT]
WORK=os.environ.get('BLIPZ_WORK','/home/claude/blipz-work'); os.makedirs(WORK, exist_ok=True); os.chdir(WORK)
KOKORO=os.environ.get('KOKORO_DIR','/home/claude/kokoro-en-v0_19')
F0M = 2.15; FORMANT = 1.20; SPEED = 1.1
SR = 44100; KS = 24000
cfg = sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(vits=sherpa_onnx.OfflineTtsVitsModelConfig(),
      kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(model=KOKORO+"/model.onnx", voices=KOKORO+"/voices.bin",
      tokens=KOKORO+"/tokens.txt", data_dir=KOKORO+"/espeak-ng-data"), num_threads=1, provider="cpu"))
tts = sherpa_onnx.OfflineTts(cfg)

def vox(x, e):
    x64 = x.astype(np.float64)
    f0, t = pw.harvest(x64, KS, f0_floor=70, f0_ceil=400, frame_period=5.0); f0 = pw.stonemask(x64, f0, t, KS)
    sp = pw.cheaptrick(x64, f0, t, KS); ap = pw.d4c(x64, f0, t, KS)
    f = f0.copy(); v = f > 0
    if v.sum() < 12: return x
    idx = np.where(v)[0]
    for a, b in zip(idx[:-1], idx[1:]):
        if 1 < b-a <= 5: f[a:b+1] = np.interp(np.arange(a, b+1), [a, b], [f[a], f[b]])
    v = f > 0; lf = np.zeros_like(f); lf[v] = np.log(f[v]); i = 0; n = len(f)
    while i < n:
        if v[i]:
            j = i
            while j < n and v[j]: j += 1
            if j-i >= 7: lf[i:j] = gaussian_filter1d(medfilt(lf[i:j], 5), 1.5)
            i = j
        else: i += 1
    m = lf[v].mean(); pos = np.linspace(0, 1, v.sum()); ramp = np.clip((pos-0.5)/0.5, 0, 1)*e['sl']*np.log(2)/12
    new = m+e['k']*(lf[v]-m)+e['st']*np.log(2)/12+ramp
    fn = np.zeros_like(f); fn[v] = np.clip(np.exp(new)*F0M, 90, 560)
    nb = sp.shape[1]; idx2 = np.clip(np.arange(nb)/FORMANT, 0, nb-1); lo = np.floor(idx2).astype(int); hi = np.minimum(lo+1, nb-1); w = idx2-lo
    sp2 = gaussian_filter1d(sp[:, lo]*(1-w)+sp[:, hi]*w, 0.8, axis=0); ap2 = np.clip(ap*0.88, 0, 1)
    y = pw.synthesize(np.ascontiguousarray(fn), np.ascontiguousarray(sp2), np.ascontiguousarray(ap2), KS, 5.0).astype(np.float32)
    return y/np.max(np.abs(y))*np.max(np.abs(x))

def write(path, x, sr):
    with wave.open(path, "w") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(x, -1, 1)*32767).astype(np.int16).tobytes())
def read(path):
    with wave.open(path) as w: return np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)/32767

def line(i):
    sents = re.split(r'(?<=[.?!])\s+', CAPS[i]); out = []; segs = []; pos = 0.0
    for j, s in enumerate(sents):
        e = EMO[i][j]
        a = tts.generate(s.replace("YOUR", "your"), sid=6, speed=SPEED)
        x = np.array(a.samples, dtype=np.float32); x = x/np.max(np.abs(x))
        nz = np.where(np.abs(x) > 0.02)[0]; x = x[max(0, nz[0]-int(0.03*KS)):nz[-1]+int(0.06*KS)]
        x = vox(x, e)
        out.append(x); segs.append((pos, pos+len(x)/KS, e['vol'], s)); pos += len(x)/KS
        if j < len(sents)-1:
            p = np.zeros(int(0.17*KS), dtype=np.float32); out.append(p); pos += len(p)/KS
    x = np.concatenate(out)
    write(f"{NAME}_raw{i}.wav", x*0.9, KS)
    af = f"aresample={SR},highpass=f=120,lowpass=f=9500,acompressor=threshold=0.14:ratio=2.2:attack=10:release=140:makeup=1.6"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{NAME}_raw{i}.wav", "-af", af, "-ar", str(SR), "-ac", "1", f"{NAME}_pro{i}.wav"], check=True)
    y = read(f"{NAME}_pro{i}.wav"); y = y/np.max(np.abs(y))*0.8
    env = np.ones(len(y), dtype=np.float32)
    for a, b, vol, _ in segs: env[int(a*SR):min(len(y), int((b+0.12)*SR))] = vol
    y = y*gaussian_filter1d(env, 0.05*SR); f = int(0.012*SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
    pickle.dump((x, segs, y), open(f"{NAME}_line{i}.pkl", "wb"))
    print(i, "len", round(len(y)/SR, 2), flush=True)

if __name__ == "__main__":
    for i in range(int(sys.argv[1]), int(sys.argv[2])): line(i)
