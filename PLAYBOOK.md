# Blipz daily Shorts playbook

Every run posts **1 "In This Town" Short** (owner's choice, Dec 17 2026 — Windsor allows 1 upload/day). If LOG.md has a video marked NOT uploaded, upload the oldest of those instead of making a new one; otherwise make **1 new Short** for the Blipz YouTube channel. Upload it **private**
(the owner reviews and publishes them himself). Follow every step; don't skip the checks.

## What works on Blipz (from the channel's own stats, Dec 2026)
- Best Short: "something took one sock every night" — 86% average watched, most subscribers gained.
- Formula to repeat every time:
  1. **Hook in line 1:** "In this town, ..." + one strange rule or mystery. Present tense. No explanation yet.
     **Put "you/your" in line 1 and the title** (e.g. "In this town, your birth month picks your superpower.") —
     the viewer-directed hook kept 61.6% vs 38–54% for the others. First frame bright, one big character facing camera.
     **By 0:03 show the strange thing actually happening on screen, and make line 2 raise the stakes personally**
     (every Short so far loses 25–40% of viewers between 0:03 and 0:10 — see LESSONS.md).
  2. **Hold the answer back** until about 2/3 of the way in. Build suspense: a kid hero stays up / sneaks out / follows clues.
  3. **Twist: the scary thing is actually kind** (a misunderstood creature) — or a fair, satisfying payoff.
  4. **Heartwarming ending**, then a **personal question about the viewer** ("What's YOUR ___?", "Which one would you pick?") —
     these get far more comments than YES/NO. Use the chips ending (options to pick) rather than the YES/NO poll.
  5. **30–36 seconds**, 10–11 narration lines, a new shot every 2–3 s, captions word-by-word. Shorter Shorts keep more viewers.
  6. Make the last line connect back to the first so the loop/replay feels natural.
- Every Short needs a **different setting, different characters and a different creature/twist** from all earlier ones (check `stories/LOG.md`).
- Keep it kid-friendly (younger audience): spooky-cute, never gory or truly frightening.

## Owner's tutorial rules (Dec 28 2026 — from "How Shorts get views / 5 mistakes" video the owner shared; these override older rules above where they differ)
YouTube shows a Short to a few people; if most **stop and stay** it gets pushed, if most swipe it stops. So every Short needs two things:
1. **Frame 0 must look STRANGE, not just pretty.** One-second test: export frame 0 (`ffmpeg -ss 0 -i <mp4> -frames:v 1`) and look at it
   for one second as a stranger would. It passes only if someone would ask "What is he doing?!" — the gag must be mid-action in that
   single frame (e.g. a kid being dragged down the street by his own boots), big and clear, not a kid standing and pointing at it.
   If frame 0 doesn't pass, change the picture before building.
2. **Make people ask WHY, and hold the answer back until near the end.** Line 1 = something odd done on purpose/by itself
   ("…walk away by themselves" → why?). Don't reveal the creature before ~65% of the runtime. 9-line shape:
   1 hook (strange thing) · 2 it happens to ME · 3 three quick versions · 4 a clue · 5 a bigger, weirder clue (suspense, still no answer) ·
   6 REVEAL (big cute close-up) · 7 why it did it · 8 whole-town fix + loop line · 9 question.
3. **Something new every 2–3 s** — a new picture, a new problem or a new joke. Watch the test frames/finished video; cut any stretch
   where nothing new happens.
4. **Big, familiar topic.** Pick an everyday thing every kid and parent knows (boots, beds, the bath, the school bus, the fridge, toothbrushes,
   the dinner table, the car) and show something strange about it. Small/niche topics get far fewer views even when retention is good.
   **Keep the title simple** — anyone must get it instantly ("In this town, your bed rolls away at night…").
5. **Fix the right thing — check two numbers, change ONE thing at a time.** Hashtags, posting time and posting more aren't the problem.
   - **Stay number** ("stayed to watch" isn't in Windsor; use `engaged_views ÷ views` as the stand-in): low → fix the first picture.
   - **Average % watched / average view duration**: low → cut slow parts.
   - Both good but few views → pick a bigger, more familiar topic.
   Each run, write in LESSONS.md which ONE thing this Short changes vs. the last one, so the next run can tell what worked.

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
   Follow the 9-line shape in "Owner's tutorial rules" (reveal no earlier than line 6).
2. Write `stories/<name>.py` by copying the closest example (`snow.py` night/winter, `light.py` night/sea + interior,
   `truck.py` sunny day). Change: `NAME`, `HOT` words, minimum `DUR` per scene, the `build(si,t,p)` scenes (one per line),
   `ending()` (poll or chips), `TESTPTS`, and `audio()`. New props go in your story file (or `engine/props3.py`).
   Draw what the line says, at the moment it is said.
3. Test frames first: `python3 make_video.py <name> /home/claude/out/<name>.mp4 test` and **look at the .jpg**.
   Fix anything cut off at the frame edge, hidden behind props, too dark, or empty. Repeat until every scene reads clearly.
   Do the one-second "What is he doing?!" test on the very first test frame; redesign scene 0 until it passes.
4. Build: `python3 make_video.py <name> /home/claude/blipz-shorts/videos/<YYYY-MM-DD>_<name>.mp4` (~10–15 min each).
5. Check 8–12 frames spread through the finished video (ffmpeg `-ss` before `-i`) before uploading.

## Study every previous Short FIRST (every run, before writing anything)
Use the Windsor YouTube connector (account 186857), `get_data`, `date_preset` "last_30dT" (the plan only allows 30 days):
- Compute each video's stay number = `engaged_views ÷ views` and compare it alongside average % watched (see "Owner's tutorial rules" 5).
- Per video: `video`, `video_title`, `published_at`, `views`, `engaged_views`, `average_view_duration`,
  `average_view_percentage`, `likes`, `comments`, `shares`, `subscribers_gained`, `video_length`.
- For the best and worst videos, also pull audience retention (`elapsed_video_time_ratio`, `audience_watch_ratio`,
  `relative_retention_performance`, filter `video eq <id>`) to see where viewers drop off.
- Compare every video against each other: which hooks, lengths, settings, creatures, twists and endings had the highest
  average % watched, engaged views, subscribers gained and comments. Write 3–5 bullet "lessons" in `stories/LESSONS.md`
  (append a dated section) and apply them to the new stories: keep what worked, fix what lost viewers
  (e.g. if people leave at 0:05, make the hook faster; if short ones retain better, go shorter).
- Also read `stories/LOG.md` and every story file so nothing repeats.

## Uploading (Windsor.ai YouTube connector, account id 186857)
**Limit (Dec 2026):** the Windsor free plan allows only **1 YouTube upload per day** (resets at midnight Pacific). Extra videos are refused with "daily YouTube upload limit" — so each run uploads exactly 1 video.
1. Commit the mp4 to `videos/` and push to `main` (each well under 100 MB).
2. Public file URL: `https://raw.githubusercontent.com/DylanBarrett80/Blipz-shorts/main/videos/<file>.mp4`
   (check it with `curl -sI` → HTTP 200 before uploading).
3. Upload each with the Windsor `upload_video` action:
   - `privacy_status`: **"private"** (always — the owner publishes himself)
   - `made_for_kids`: **false** (the upload tool requires an answer; the owner confirmed "not made for kids" is fine)
   - The AI / altered-content setting can't be set by the tool; it stays "No", which the owner wants.
   - `title`: "In this town, ..." hook ending with "…", max ~60 characters. **No hashtags in the title.**
   - `description`: 1–2 sentence teaser that doesn't spoil the twist, a blank line, the ending question + "Comment below! 👇",
     a blank line, then **exactly the channel's hashtags** (the owner's own set, always all of them, in the description only):
     `#inthistown #town #roblox #animation #crazy #trythatinasmalltown #dothingsyoudontwanttodo #rainbowfriends #butifyoucloseyoureyes #crazyrules #gaming`
   - `tags`: ["in this town", "animation", "story", "cartoon", "town"] + 2–3 story words
   - `category_id`: "24" (Entertainment)
4. Add a line per video to `stories/LOG.md` (date, name, title, YouTube id) and push.
5. Report to the user: the title, its YouTube link, and a reminder they're private for review.

