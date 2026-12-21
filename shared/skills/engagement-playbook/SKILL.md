---
name: engagement-playbook
description: Use on every Little Panda post (carousel, still or video) before it goes to Dana, and whenever she asks how to get more likes, comments, saves or shares. Adds one fun device (humor, quiz, mystery, game, myth vs fact), a hook that pays off on the swipe, an easy comment or tag ask, and the copy-ready caption block, then runs the layout and honesty checks Dana has set. Shared by explainer-carousel, course-explainer-video, deal-decoded-script, tiktok-hook and video-producer.
---

# Engagement playbook

What Little Panda has learned so far about getting people to stop, like, comment and save, and the checks every post goes through before Dana sees it. The formats (`explainer-carousel`, `course-explainer-video`, `deal-decoded-video`) decide how a post **looks**; this skill decides how it **lands**.

## Why this exists
By 2026-12-07, the 15 posts on the AI account had a median of **2 likes**, **no comments**, and 6 saves spread over 4 posts (see [`little-panda-ai/metrics/2026-12-07.csv`](../../../little-panda-ai/metrics/2026-12-07.csv) and [`little-panda-ai/insights.md`](../../../little-panda-ai/insights.md)). Clear, accurate explainers alone weren't enough. The best performer (5 likes) was the one that played like a game: single-player vs multiplayer AI as a video-game versus screen. Abstract term definitions did worst (0–1 likes). So Dana wants every post to be **entertaining first, then clear**: humor, quizzes, mysteries, games.

The two accounts have different audiences, so each keeps its own `insights.md`: check the one for the account you're posting to, and don't assume an AI lesson holds for Deal Decoded until its numbers say so. These are early signals from likes only (no view counts yet). Treat them as a direction to test, and let `engagement-analyst` confirm or overturn them as numbers come in.

## 1. Pick one fun device
Every post gets exactly one, chosen to fit the topic. Record it in the episode header as `fun_device:`.

| Device | Shape | Little Panda example |
|---|---|---|
| `humor` | A silly, relatable scenario with characters that carries the real idea | Embeddings as a dating app for words: Pizza swipes right on Tacos, "it's complicated" with Pineapple, left on Taxes |
| `mystery` | A whodunit or puzzle on slide 1, solved on the swipe | Knowledge graphs as a conspiracy board: "Who's after the smoothie?" (it's always the cat) |
| `quiz` | Ask the viewer to guess before they swipe; reveal the answer | "Which AI would you trust? One says NO, one says YES" (RAG dog-Friday memo); "Guess the price before you swipe" for a deal |
| `game` | Dress the idea as a game screen, level-up, scoreboard or character select | Single-player vs multiplayer AI as a player-select screen (best post so far) |
| `myth-vs-fact` | A belief people hold, busted on the next slide | "Your AI is smarter than it acts" (hobbling) |

How to find it: ask "what everyday drama, game or guessing moment could this idea star in?" Cats, pets, food, dating, office life, group chats and parents are reliably funny and relatable. Give the idea a character with a name (Mr. Whiskers, Pizza) when you can.

## 2. Make the hook a promise the swipe keeps
- **The topic name is the biggest text on both slides** (e.g. KNOWLEDGE GRAPHS), with the joke or hook under it in smaller type. Fun gets the stop; the name tells people what they're learning. Model: the [knowledge graph cat post](../../../little-panda-ai/episodes/ai-concepts/2026-12-06-007-knowledge-graph.md).
- Slide 1 (or the first 2 seconds) is a **short teaser**: the hook, one line, a swipe prompt. No diagram, no answer.
- Open a question the viewer wants closed: a whodunit, a guess, two answers that disagree, a surprising claim. Slide 2 pays it off in the first thing they read.
- Write it with `tiktok-hook`; the `quiz`, `mystery` and `funny-scenario` patterns there pair with the devices above.

### Videos: moving from the first frame
On TikTok people decide to stay or scroll in about a second, and a still or empty opening reads as a slow or frozen video. So every video's opening screen is animated from frame one (Dana, 2026-12-15):
- **Frame 0 is never blank.** At t = 0 the hook headline (or the topic name) is already on screen, at least partly drawn. Don't fade the first scene in from an empty panel; start entrances mid-motion instead (a word already halfway through its rise, a line already drawing).
- **Something moves in the first 0.3 s, and motion keeps going through the whole hook** (about the first 3 s). Good moves: headline words punching in one after another, a number counting up, quiz options A and B sliding in and a pointer wobbling between them, a red string drawing between pins, a character icon popping in, a progress or loading bar filling, an arrow sweeping.
- **The motion acts out the hook**, not just decoration: a quiz flips its options in, a mystery draws its clue, a big number counts up, a versus screen slams the two sides together.
- **Still readable.** The main headline settles by about 1.5 s and holds still long enough to read; the movement continues around it. No strobe or fast flashing.
- **Check it:** preview stills of the hook at t = 0, 0.5, 1.0 and 2.0 s. Frame 0 must show the hook, and no two of those frames may look the same.

## 3. Ask for one easy action
Almost nobody comments yet, so every caption ends with **one** ask that takes two seconds. Record it as `engagement_ask:`.

| Ask | Example |
|---|---|
| `comment-question` | "Comment your pizza's perfect match 👇 (pineapple people, we see you)" · "Which AI got it right? A or B 👇" |
| `tag-a-friend` | "Tag the friend whose cat would 100% steal this smoothie." |
| `poll` | "Team classic or team agentic? Drop a 1 or a 2." |
| `save` | "Save this for your next meeting" (for a cheat-sheet slide worth keeping) |

Good asks have an obvious, low-effort answer (a letter, a number, an emoji, a name). Avoid open "thoughts?" questions.

## 4. Write the caption block
Every post goes to Dana with **one fenced code block** she can copy in one tap, holding, in order: a catchy **title**, a short **description** (the caption text, ending with the ask), and the **hashtags** (4–8, the series tag first or second). Same block in the post's episode file.

````
```
Pizza swiped right on tacos. 🍕💘🌮

AI runs a dating app for words. An embedding model writes every word's profile as a list of numbers, and cosine similarity plays matchmaker. Comment your pizza's perfect match 👇

#Embeddings #AIConcepts #AIExplained #TechTok #LearnOnTikTok
```
````
If the on-screen hook differs from the title, give it in a second code block.

## 5. Check before hand-off
**Fun and engagement**
- [ ] One fun device, and a friend would smile, guess or want to tag someone.
- [ ] Slide 1 is a teaser that opens a question; slide 2 answers it at once.
- [ ] The caption ends with one easy ask.
- [ ] **Video:** the opening screen moves from frame one (hook visible at t = 0, motion within 0.3 s and through the first ~3 s; see "Videos: moving from the first frame").

**Clear to a layman** (Dana's rule)
- [ ] One clear takeaway up front, tied to something people already use.
- [ ] One everyday analogy and one real, named example told in full (see `explainer-carousel`).
- [ ] No unexplained jargon; full sentences, not clipped fragments.

**Video pacing** (Dana's rules, videos only)
- [ ] Frame 1 already shows the topic name and the hook; motion starts within 0.3 s.
- [ ] No near-empty frame at any cut; no fades to a blank panel.
- [ ] Not rushed: every scene leaves 3–4 s to read its last line (the pace of the earlier videos, about 55–65 s).

**Layout** (Dana's rules)
- [ ] The topic name is the largest text on slide 1 and slide 2.
- [ ] Body text on a dense info slide is about **42 px or larger** on the 1080×1920 canvas; if it doesn't fit, cut words or add a slide.
- [ ] The panel sits centered in TikTok's safe band; nothing under the caption area or the right-hand buttons.
- [ ] Clutter in the photo is cropped or zoomed away, never covered by moving the panel.
- [ ] On a bright photo, a light palette matched to the photo's own colours.

**Honest**
- [ ] Every fact is sourced and fact-checked, worded no stronger than the source.
- [ ] Jokes and made-up examples are obviously jokes, or labeled ("made-up example", "drawn in 2D for fun").
- [ ] Humor punches at situations, never at people or groups.

## 6. Record it
In the episode header: `fun_device`, `engagement_ask`, `hook_pattern`, `look`. The `engagement-analyst` cuts by these, so we learn which devices actually earn likes and comments.
