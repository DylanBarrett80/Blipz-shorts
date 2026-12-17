"""Build one finished Short from a story.

Usage:  python3 make_video.py <story_name> <output.mp4> [test]

Needs stories/<story_name>_script.py (narration lines + emotion) and
stories/<story_name>.py (scenes, audio, ending). See PLAYBOOK.md.
With "test" it only renders a contact sheet of sample frames to <output>.jpg.
"""
import os, sys, subprocess, glob, time
ROOT = os.path.dirname(os.path.abspath(__file__))
name, out = sys.argv[1], os.path.abspath(sys.argv[2])
WORK = os.environ.setdefault('BLIPZ_WORK', '/home/claude/blipz-work')
os.makedirs(WORK, exist_ok=True)
os.environ.setdefault('KOKORO_DIR', '/home/claude/kokoro-en-v0_19')
py = sys.executable
story = os.path.join(ROOT, 'stories', name+'.py')
script = __import__('importlib').import_module
sys.path.insert(0, os.path.join(ROOT, 'stories'))
n = len(script(name+'_script').SCRIPT)

def run(cmd, env=None):
    print('>>', ' '.join(cmd), flush=True)
    subprocess.run(cmd, check=True, env=env or os.environ)

t0 = time.time()
# 1. narration (two halves in parallel)
if not all(os.path.exists(f"{WORK}/{name}_line{i}.pkl") for i in range(n)):
    env = dict(os.environ, VNAME=name); half = (n+1)//2
    ps = [subprocess.Popen([py, os.path.join(ROOT, 'engine', 'voice3.py'), str(a), str(b)], env=env) for a, b in ((0, half), (half, n))]
    for p in ps:
        if p.wait() != 0: sys.exit("voice failed")
if len(sys.argv) > 3 and sys.argv[3] == 'test':
    run([py, story, 'test', out.replace('.mp4', '.jpg')]); sys.exit(0)
# 2. scenes (two processes)
ev = [str(i) for i in range(0, n, 2)]; od = [str(i) for i in range(1, n, 2)]
ps = [subprocess.Popen([py, story, 'render']+ev), subprocess.Popen([py, story, 'render']+od)]
for p in ps:
    if p.wait() != 0: sys.exit("render failed")
# 3. audio + captions
run([py, story, 'audio'])
ps = [subprocess.Popen([py, story, 'caps']+ev), subprocess.Popen([py, story, 'caps']+od)]
for p in ps:
    if p.wait() != 0: sys.exit("captions failed")
# 4. assemble
lst = f"{WORK}/{name}_list.txt"
open(lst, 'w').write("".join(f"file '{WORK}/{name}_cap{i}.mp4'\n" for i in range(n)))
run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-i', f"{WORK}/{name}_mix.wav",
     '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out])
print(f"done {out} in {time.time()-t0:.0f}s")
