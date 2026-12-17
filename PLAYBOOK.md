# Blipz daily Shorts playbook

Every run makes **3 new "In This Town" Shorts** for the Blipz YouTube channel and uploads them **private**
(the owner reviews and publishes them himself). Follow every step; don't skip the checks.

## What works on Blipz (from the channel's own stats, Dec 2026)
- Best Short: "something took one sock every night" — 86% average watched, most subscribers gained.
- Formula to repeat every time:
  1. **Hook in line 1:** "In this town, ..." + one strange rule or mystery. Present tense. No explanation yet.
  2. **Hold the answer back** until about 2/3 of the way in. Build suspense: a kid hero stays up / sneaks out / follows clues.
  3. **Twist: the scary thing is actually kind** (a misunderstood creature) — or a fair, satisfying payoff.
  4. **Heartwarming ending**, then a **question to the viewer** (YES/NO poll or "comment your ___") — comments and shares are the channel's weakest numbers.
  5. **35–45 seconds**, 12–13 narration lines, a new shot every 2–4 s, captions word-by-word.
- Every Short needs a **different setting, different characters and a different creature/twist** from all earlier ones (check `stories/LOG.md`).
- Keep it kid-friendly (younger audience): spooky-cute, never gory or truly frightening.

## Look and sound (already built into the engine)
- Flat 2D cartoon characters with outlines, blocky kid bodies, moving 3D-style camera, soft shadows, glows, color grade.
- Same narrator every video (Kokoro voice sid 6, pitched up — engine/voice3.py). Captions: Inter Black Italic, white with
  black outline, current word yellow + pop, key words in `HOT` stay yellow.
- Synth music per act (curious → tension → magical reveal → bouncy happy ending) + matching sound effects.

## Setup (fresh session)
```bash
pip install --break-system-packages -q "sherpa-onnx==1.10.46" pyworld scipy
cd /home/claude && curl -sL -o kokoro.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/kokoro-en-v0_19.tar.bz2 && tar xjf kokoro.tar.bz2
export KOKORO_DIR=/home/claude/kokoro-en-v0_19 BLIPZ_WORK=/home/claude/blipz-work
```
(ffmpeg, PIL and numpy are already installed.)

## Making one Short
1. Pick a new idea (not in `stories/LOG.md`). Write `stories/<name>_script.py` — copy the format of `stories/snow_script.py`
   (list of `(line, [E(semitones, range, end_slope, volume) per sentence])`). End on a question.
2. Write `stories/<name>.py` by copying the closest example (`snow.py` night/winter, `light.py` night/sea + interior,
   `truck.py` sunny day). Change: `NAME`, `HOT` words, minimum `DUR` per scene, the `build(si,t,p)` scenes (one per line),
   `ending()` (poll or chips), `TESTPTS`, and `audio()`. New props go in your story file (or `engine/props3.py`).
   Draw what the line says, at the moment it is said.
3. Test frames first: `python3 make_video.py <name> /home/claude/out/<name>.mp4 test` and **look at the .jpg**.
   Fix anything cut off at the frame edge, hidden behind props, too dark, or empty. Repeat until every scene reads clearly.
4. Build: `python3 make_video.py <name> /home/claude/blipz-shorts/videos/<YYYY-MM-DD>_<name>.mp4` (~10–15 min each).
5. Check 8–12 frames spread through the finished video (ffmpeg `-ss` before `-i`) before uploading.

## Uploading (Windsor.ai YouTube connector, account id 186857)
1. Commit the 3 mp4s to `videos/` and push to `main` (each well under 100 MB).
2. Public file URL: `https://raw.githubusercontent.com/DylanBarrett80/Blipz-shorts/main/videos/<file>.mp4`
   (check it with `curl -sI` → HTTP 200 before uploading).
3. Upload each with the Windsor `upload_video` action:
   - `privacy_status`: **"private"** (always — the owner publishes himself)
   - `made_for_kids`: **false** (required by the API; the owner can change the audience in YouTube Studio before publishing)
   - `title`: "In this town, ..." hook ending with "…", max ~60 characters
   - `description`: 1–2 sentence teaser that doesn't spoil the twist + the ending question + `#shorts #inthistown #animation #story`
   - `tags`: ["shorts", "in this town", "animation", "story", "cartoon"] + 2–3 story words
   - `category_id`: "24" (Entertainment)
4. Add a line per video to `stories/LOG.md` (date, name, title, YouTube id) and push.
5. Report to the user: the 3 titles, their YouTube links, and a reminder they're private for review.

## Before writing new stories, check the stats
Use the Windsor YouTube connector (`get_data`, last 30 days: video_title, views, engaged_views, average_view_percentage,
subscribers_gained, comments) and lean the new stories toward whatever kept people watching longest.
