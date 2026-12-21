---
name: course-explainer-video
description: Use when turning course or learning notes into a Course Explainer (or AI Vocab) TikTok. Renders a 60-90 second, 1080x1920, silent MP4 in the house frosted-panel look, with animated diagrams, timed for the creator's voiceover.
---

# Course Explainer: video renderer

> For a swipe version of the same idea (still slides, no voiceover), use [`explainer-carousel`](../explainer-carousel/SKILL.md). Both share these drawing helpers.
>
> **Safe zone:** the renderer scales the top bar and panel into TikTok's safe band (x 64–944, y 410–1430), clear of the top tabs, side buttons and caption, and only the background fills the screen. Lay scenes out as before.
>
> **Every post should look different.** Besides the built-in frosted panel, a video can bring its own look exactly like a carousel: put `base` (returns the full 1080x1920 background with its panel), `box` (the design area fitted into the safe band) and `chrome` (`chrome(d, gt, si, lt)`, the top bar) in `META`. [`examples/webhooks-polling.py`](examples/webhooks-polling.py) reuses its carousel's order-ticket look this way. Check `look:` in recent episode headers so nothing repeats.
>
> **Turning a carousel into a video:** Dana has seen videos get more engagement than carousels (2026-12-09), so when a carousel lands well, offer the video version. Copy the carousel's `base` and drawing pieces into the video file, then make each slide's beats move (bubbles pop in, arrows fly, a race fills up).

The go-forward standard for Little Panda Studio explainers made from notes (Course Explainers, and AI Vocab until it has its own skill). It turns one module's notes into a vertical video with no audio: the creator records the voiceover to the scene start times.

- [`course_explainer.py`](course_explainer.py) holds the look, the drawing helpers and the render loop. Change it only to change the look for every video.
- Each video is one small Python file that defines `META`, `DUR` and `SCENES`. Start from [`examples/agentic-ai-m5-autonomous-agents.py`](examples/agentic-ai-m5-autonomous-agents.py).

## Look
- **Background:** a soft dusk gradient (navy to warm orange) with blurred bokeh circles, generated in code. A photo of the creator's can replace it with `BG=/path/photo.jpg` (Module 5 uses a Presidio photo); the gradient is the fallback.
- **Frosted panel:** a blurred, white-washed rounded panel (x 40–984, y 395–1445) holds all content. Text inside runs x 84–940, clear of TikTok's right-side buttons and caption.
- **Colors:** ink `#121A2C` text, indigo `#4F46E5` accent, orange `#EC7828` for movement and the middle option, green `#10966A` for good or safe, red `#D63C3C` for risk, gray `#5C667A` for secondary text.
- **Type:** Anton headlines, JetBrains Mono labels and code, Inter body.
- **Fixed chrome** on the photo above the panel: `COURSE EXPLAINER` at left, course and module (e.g. `AGENTIC AI · M5`) at right, and a segmented progress bar with one segment per scene. Scenes cut hard (no fade), and every scene's header is on screen at the cut.
- No panda, no logos, no photos of real people.

## Pacing: no lull at the start, then a calm, readable pace (Dana, 2026-12-08/09)
Dana wants two things that pull in opposite directions, so get both right:
1. **No lull at the start.** A slow or empty opening confuses people ("what's going to happen?") and they scroll away.
   - **Frame 1 is already a full screen.** The hook's topic name, question and pictures are drawn at t = 0 (no fade-in of the title, no empty panel), and something starts moving within the first 0.3 s. The quiz question or hook line lands by about 2 s.
   - **Hard cuts, no blank frames.** The renderer cuts hard between scenes by default (set `META['fade'] = True` only if Dana asks for fades). Draw each scene's header without a fade, or set `META['start_in']` (e.g. 0.3 s) so each scene opens with its header already on screen.
2. **Not rushed anywhere else.** The webhooks video v1 (36 s, quick pops, 2 s tails) was "too fast moving"; Dana wants the pace of the earlier videos (agentic memory, about 63 s for 7 scenes).
   - Give each idea scene about **9–11 s**: animations that a viewer can follow (steps about 0.6–1 s apart), then **3–4 s** to read the last line before the cut. Hook about 6 s, cheat sheet about 8 s. A 6-scene video lands around 55 s.
   - `META['speed']` scales every animation: below 1 slows a scene file that feels rushed (the webhooks video uses 0.7), above 1 speeds up one that drags. Change `DUR` with it.
   - No dead time either: no long static holds beyond the reading time, no fades to an empty panel.
- **Check it.** After rendering, look at frame 1, the frame at every cut (`ffmpeg -ss <cut + 0.03> -i out.mp4 -frames:v 1 f.png`), and the last frame of each scene: none empty, and everything has appeared before its scene ends. Then watch it once at full speed: could a newcomer read every line?
- **The point is the big text, numbered.** Topic name is the biggest text on the hook; each scene's point sits right under its title in large bold type, never in small print or a footer. When covering a list, say how many up front and number them on every scene ("1 of 3").
- **Nothing about Dana on screen.** No name, job, pets, resume or TikTok in examples; use generic made-up details (a customer, a store, a pizza).
- **Quiz covers name the players.** On a quiz or game, the first frame names the category and the options (lesson from the voice AI game).

## Video shape (default for notes-heavy course videos, about 60 s)
| Scene | What it does |
|---|---|
| Hook (≈6 s) | Kicker with module number, a three-line question headline (last line in accent), 2–3 topic chips, one plain sentence, source line |
| 3–5 idea scenes (9–11 s each) | Label `0N / ...`, one Anton title, then **one animated diagram** that shows the idea (steps appearing, bars filling, code typing, nodes passing packets), then a short takeaway line or a big Anton punchline |
| Cheat sheet (≈8 s) | `SCREENSHOT THIS` chip, 4–6 rows of `LABEL · one line`, `FOLLOW FOR THE / NEXT MODULE.` and a source line naming the course and module |

One idea per scene. Show it, don't list it: each scene needs a moving diagram, not just bullets.

## Examples
- [`examples/agentic-ai-m5-autonomous-agents.py`](examples/agentic-ai-m5-autonomous-agents.py): frosted panel, Course Explainer, voiced.
- [`examples/webhooks-polling.py`](examples/webhooks-polling.py): webhooks vs. polling (push vs. pull), own order-ticket look over a photo, A-or-B quiz, 54 s: full first frame, then a calm pace (`speed` 0.7). Good model for an AI Concepts video.

## Helpers you write scenes with
`label(d, t, text)`, `title(d, t, text)`, `rise(...)` (fade-and-rise text), `para(...)` (wrapped text), `box(...)` (white card), `chip(...)`, `node(...)` (circle with a letter), `arrow(...)`, `check(...)`, `fit(font, text, maxw, size)` (shrinks to fit), `prog(t, start, dur)` (eased 0→1). Every scene is `def s_name(d, t)` where `t` is seconds into the scene and `d` draws on a transparent layer; pass the fade value `a` as the alpha to every draw call.

## Make it land
Before writing scenes, load [`engagement-playbook`](../engagement-playbook/SKILL.md) and choose one fun device for the video. For a video that usually means a **quiz** beat ("Pause: which pattern would you use here?", answered in the next scene), a running **funny scenario** (one character the patterns happen to), or a **game** framing (levels, a scoreboard). End on the cheat sheet with one easy comment ask, and hand Dana the title, caption and hashtags in one code block.

**The opening screen moves from the first frame.** Follow "Videos: moving from the first frame" in [`engagement-playbook`](../engagement-playbook/SKILL.md). In practice for `s_hook`:
- Start the first headline line's `rise` at a negative time (e.g. `-0.15`) so it is already visible and still moving at t = 0; the first scene has no fade-in, so whatever `s_hook` draws at t = 0 is the first frame people see.
- Give the hook its own small animation that acts out the hook and keeps running until about 3 s: words punching in, a count-up, A/B options sliding in, a pulsing chip or pointer. Chips and the plain sentence can still arrive later.
- Let the headline settle by about 1.5 s so it can be read.
- Check it in the preview step by adding `0 0.5 1 2` to the stills: frame 0 must already show the hook, and those four frames must all look different.

## Steps
1. **Get the ideas.** If no hook was chosen yet, write one with the `tiktok-hook` skill first. Read the module note (in Learn-and-Reflect, or notes the creator pastes). Pick the 3–5 ideas that teach best. Put only claims from the notes on screen; mark any example you invent (sample code, sample steps, role names) as illustrative when you hand off.
2. **Install fonts** (once per machine), same as `deal-decoded-video`:
   ```bash
   mkdir -p ~/dd-fonts && cd ~/dd-fonts
   for p in anton jetbrains-mono inter; do npm pack @fontsource/$p >/dev/null 2>&1; mkdir -p x && tar xzf fontsource-$p-*.tgz -C x && rm -rf fontsource-$p && mv x/package fontsource-$p && rmdir x; done
   ```
   Needs Python 3 with Pillow, and ffmpeg.
3. **Write the video file** `examples/<course>-m<N>-<slug>.py`: copy the example, set `META` (`course_tag`, `output`), `DUR`, and rewrite the scenes. Keep the hook and cheat sheet shapes.
4. **Preview.** `python3 course_explainer.py examples/<file>.py stills <one time near the end of each scene>`, put the frames side by side and look. Check for overlapping text, anything below y≈1430, and empty panels. Fix and check again. Then check the pacing rules above: a full first frame, the frame at every cut, and time to read every scene.
5. **Render.** `python3 course_explainer.py examples/<file>.py render` (scenes render in parallel, about 40 s).
6. **Add the voiceover** (once the creator sends takes, one clip per scene in recording order): transcribe them, set `DUR` so each scene is its clip plus about 0.6 s, move each animation cue to the moment it's spoken, then `python3 course_explainer.py examples/<file>.py render --voice s1.mp3 s2.mp3 ...`. Each clip starts 0.3 s into its scene (cut dead air at the start of a take with `META["voice_trim"]`, seconds per scene), the track is leveled to -14 LUFS, and the result is `<output>-voiced.mp4`. It warns if a clip runs past its scene.
7. **Hand off.** Spot-check a few frames from the MP4. Give the creator the scene start times, a suggested voiceover line per scene, and a TikTok caption with hashtags. Flag anything illustrative.

## Guardrails
- Nothing on screen that isn't in the notes, except clearly illustrative examples, which you flag.
- Name the course and module on screen (hook and source line).
- Test renders and alternates stay out of the repo; only the approved final MP4 is filed with its episode (see `video-producer`, step 5).
- Once the creator has recorded it, file the final voiceover transcript, caption and sources as an episode: `<account>/episodes/<series>/YYYY-MM-DD-NNN-<slug>.md`, with the header in `shared/episode-format.md`. The scene file stays in `examples/`.
