# 🐼 Little Panda Studio

**Little Panda Studio** is my AI teaching studio, and the toolkit behind all my TikTok accounts. It's one part of my portfolio, alongside [Deal-Decoded](https://github.com/BossDragon1120/Deal-Decoded), [Applied-AI](https://github.com/BossDragon1120/Applied-AI), [Field-Notes](https://github.com/BossDragon1120/Field-Notes) and [wearabout](https://github.com/BossDragon1120/wearabout).

| Account | Where it lives | What it teaches |
|---|---|---|
| **Little Panda** ([@littlepanda1321](https://www.tiktok.com/@littlepanda1321)) | This repo | AI and tech, made fun and clear: AI Concepts, Course Explainers |
| **Deal Decoded** _(new account, link to come)_ | Its own repo, [Deal-Decoded](https://github.com/BossDragon1120/Deal-Decoded) | $1B+ M&A deals explained for people who don't work in finance, plus M&A podcast episodes |
| _Books and podcasts_ (account to be decided) | [`books-and-podcasts/`](books-and-podcasts/) | One idea from a book or podcast I'm reading or hearing |

All of them use the same studio: the [`skills/`](skills/) and [`agents/`](agents/) in this repo. This repo holds the Claude agents and skills that produce it, and every finished episode: finding the story, writing the script, building vertical slides, assembling video with my own voiceover, and (later) posting and learning from engagement.

## Inputs

| Input | Where it comes from | What it becomes |
|---|---|---|
| 📰 **What's happening** | News and filings, watched by scout agents (e.g. new $1B+ M&A deals) | Timely explainers such as Deal Decoded |
| 📚 **What I'm learning and reading** | My notes repo, [Field Notes](https://github.com/BossDragon1120/Field-Notes): courses, meetups, research, monthly books and daily M&A Science episodes | Evergreen explainers: if I learned it, I teach it |

The learning inputs are the flywheel: every course I take and every book I read produces notes, and those notes become videos.

## Pipeline

```
 ① INPUTS                     ② SCRIPT        ③ SLIDES          ④ ASSEMBLE         ⑤ PUBLISH & LEARN
 ┌──────────────────────┐
 │ 📰 news scouts       │──┐
 │   (agents)           │  │   ┌──────────┐   ┌────────────┐   ┌──────────────┐   ┌────────────────┐
 └──────────────────────┘  ├─▶ │ talk     │ ▶ │ 9:16 TikTok│ ▶ │ slides + my  │ ▶ │ post, then     │
 ┌──────────────────────┐  │   │ track    │   │ slides     │   │ audio → MP4  │   │ track what     │
 │ 📚📖 my picks from   │──┘   │ (skills) │   │ (skills)   │   │ (agent)      │   │ works (agents) │
 │ notes + hooks        │      └────┬─────┘   └────────────┘   └──────▲───────┘   └───────┬────────┘
 └──────────────────────┘           └──── 🎙️ I review & record ───────┘                   │
            ▲                                                                              │
            └────────────────── engagement data shapes what gets made next ◀──────────────┘
```

**Why split it up this way:** **agents** are the team (who does the work): they run on their own, make decisions and call other pieces (finding deals, producing, analysing). **Skills** are the prompts and recipes (how the work is done): how a Deal Decoded script is shaped, how a carousel looks, how a post earns likes. Formats and lessons change often and agents change rarely, so a new lesson goes into one skill and every agent that loads it picks it up.

| Put it in… | When it's… | Examples |
|---|---|---|
| `agents/` | a role with a job and judgment, that decides what to do next | `deal-decoded`, `video-producer`, `engagement-analyst` |
| `skills/` | a reusable recipe or prompt: a format, a checklist, a house rule | `explainer-carousel`, `tiktok-hook`, `engagement-playbook` |
| `insights.md` (per account) | what that account's numbers currently say (rewritten by the analyst) | "playful posts beat plain definitions" |
| `episodes/` (per account) | that account's finished work and its final files | slides, videos, captions, fact checks |

Agents and skills every account uses live here, in `agents/` and `skills/`. Ones only one account uses live with that account (the Deal Decoded agent, script and video are in the Deal-Decoded repo).

## Built for TikTok first
Every format is designed for TikTok before any other platform:
- **Vertical 9:16**, so slides and video are built for a phone screen.
- **Hook in the first seconds**, with an on-screen line, because people decide within a couple of seconds whether to keep watching.
- **On-screen text throughout**, because many people watch with the sound off.
- **Key content kept clear of TikTok's on-screen buttons and caption area.**
- **60–90 seconds**: one idea per video, ending with something worth saving or screenshotting.

## Subjects and series

| Subject | Series (account) | Input | What it is | Look |
|---|---|---|---|---|
| **M&A** | [**Deal Decoded**](https://github.com/BossDragon1120/Deal-Decoded/blob/main/series/deal-decoded.md) (Deal Decoded account) | 📰 News | $1B+ M&A announcements explained for people who don't work in finance | Navy + lime |
| **AI · Tech** | [**AI Concepts**](series/ai-concepts.md) (formerly AI Vocab) | 📚 Notes | One AI or tech idea per post, usually 2 slides (teaser + infographic), made fun: a whodunit, a dating app, a game screen | A fresh look every post, on my photos |
| **AI · Tech · Business** | [**Course Explainers**](series/course-explainers.md) | 📚 Notes | The key ideas from a course module I just took | Frosted text panel over a dusk gradient, one animated diagram per idea |
| **Any** | _Books and podcasts_ ([`books-and-podcasts/`](books-and-podcasts/)) | 📖 Books | One idea from this month's book and what it changed in my thinking | |
| **Tech** | _coming_ | 📰 / 📚 | _To be defined_ | |

## Components

| Stage | Component | Type | Feeds | Status |
|---|---|---|---|---|
| ① Input | [`deal-decoded`](https://github.com/BossDragon1120/Deal-Decoded/blob/main/agents/deal-decoded.md) | Agent | Deal Decoded | ✅ Running daily |
| ② Script | [`tiktok-hook`](skills/tiktok-hook) | Skill (shared) | Every series | ✅ Built (now with quiz, mystery and funny-scenario hooks) |
| ②–③ Engage | [`engagement-playbook`](skills/engagement-playbook) | Skill (shared) | Every series | ✅ Built: fun device, easy ask, caption block, layout and honesty checks |
| ③ Slides | [`explainer-carousel`](skills/explainer-carousel) | Skill | AI Concepts, Course Explainers, Books, Podcasts (swipe format) | ✅ Built |
| ② Script | [`deal-decoded-script`](https://github.com/BossDragon1120/Deal-Decoded/tree/main/skills/deal-decoded-script) | Skill | Deal Decoded | ✅ Built |
| ② Script | `course-explainer-script` | Skill | Course Explainers | 🛠️ Planned |
| ③ Slides | `tiktok-format` | Skill (shared) | All slide builders | 🛠️ Planned |
| ③ Slides + ④ Video | [`deal-decoded-video`](https://github.com/BossDragon1120/Deal-Decoded/tree/main/skills/deal-decoded-video) | Skill | Deal Decoded | ✅ Built (silent video; voiceover added by me) |
| ③ Slides + ④ Video | [`course-explainer-video`](skills/course-explainer-video) | Skill | Course Explainers, Books | ✅ Built (silent video; voiceover added by me) |
| ③–④ Produce | [`video-producer`](agents/video-producer.md) | Agent | All | ✅ Built (from my pick to a filed episode) |
| ⑤ Publish | `tiktok-poster` | Agent | All | 💡 Idea |
| ⑤ Learn | [`engagement-analyst`](agents/engagement-analyst.md) | Agent | All | ✅ Built (needs metrics) |
| ⑤ Learn | [`engagement-report`](skills/engagement-report) | Skill | engagement-analyst | ✅ Built |

**House style: a fresh look every post.** Each post gets its own design drawn from its topic (a game screen, a dictionary card, a subway map), never the same template twice in a row. What stays constant is the series label, the swipe cue, readability and the sourcing rules.

**How the notes become videos:** in [Field Notes](https://github.com/BossDragon1120/Field-Notes), each polish skill ends a note with `## Teachable moments`. I pick the ideas from notes marked `status: done`, and `video-producer` makes them (hook options with `tiktok-hook`, then `course-explainer-video` or `explainer-carousel`), and each note's `video` field is updated so nothing gets made twice.

## Install

**Claude Code (as plugins):**
```
/plugin marketplace add BossDragon1120/Little-Panda-Studio
/plugin install little-panda-studio@little-panda-studio   # studio skills and agents
```
Deal Decoded installs from [its own repo](https://github.com/BossDragon1120/Deal-Decoded).

**Claude Code (one piece at a time):** copy a skill folder (`skills/<name>/`) to `~/.claude/skills/`, or an agent file to `~/.claude/agents/`.

**Claude.ai / Claude desktop:** zip a skill folder and upload it under *Settings → Capabilities → Skills*.

## Repo layout

```
agents/            video-producer, engagement-analyst
skills/            tiktok-hook, engagement-playbook, explainer-carousel, course-explainer-video, engagement-report
templates/         episode-format.md, metrics-format.md, metrics-template.csv
series/            AI Concepts, Course Explainers
episodes/          finished AI posts, by series
metrics/  reports/  ideas/  insights.md     the AI account's numbers and lessons
books-and-podcasts/  books and podcasts (account still open): episodes/  metrics/  insights.md
assets/photos/     every photo used in a post, metadata stripped
scripts/           small helpers (add_photo.py)
.claude-plugin/    the little-panda-studio plugin
```

**Templates and checks** live in [Dana-OS](https://github.com/BossDragon1120/Dana-OS): start new skills and agents from its [`templates/`](https://github.com/BossDragon1120/Dana-OS/tree/main/templates), and check them with its [`scripts/validate.py`](https://github.com/BossDragon1120/Dana-OS/blob/main/scripts/validate.py) (`python ../Dana-OS/scripts/validate.py .`). The GitHub check here downloads the same checker on every push.

## Principles
- **A human is in the loop on purpose.** Agents draft; I review and record every voiceover. Nothing posts without me.
- **TikTok first.** Vertical, hook up front, readable with the sound off.
- **Teach what I learn.** My course notes become videos, so learning and making content reinforce each other.
- **Primary sources only.** Figures come from filings and press releases. If a number wasn't disclosed, it isn't shown.
- **No panda on slides.** The name stays; the mascot doesn't appear on screen in any series.
- **One format per series, kept in a skill**, so each series stays consistent and is easy to change in one place.
- **Entertaining first, then clear.** Every post gets a fun device (humor, quiz, mystery, game) and an easy ask, because clear-but-plain posts earned 0–3 likes. See [`engagement-playbook`](skills/engagement-playbook/SKILL.md).

## About

Built by a strategy and M&A integration professional who works on AI adoption. Little Panda Studio is my working lab for designing agentic workflows that keep a human in the loop.

MIT licensed.
