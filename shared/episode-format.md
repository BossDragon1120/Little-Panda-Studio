# Episodes

The finished work: one file per post I've approved, filed by series, with the final files beside it.

```
episodes/<series>/YYYY-MM-DD-NNN-<slug>.md     script or slide text, caption block, sources, fact check
episodes/<series>/YYYY-MM-DD-NNN-<slug>/       the final files: slide PNGs or video.mp4 (and src/ if the spec isn't in a skill)
```

Series folders, by account folder: `little-panda-ai/episodes/` holds `ai-concepts` and `course-explainers`; `deal-decoded/episodes/` holds `deal-decoded` (and M&A podcast episodes); `books-and-podcasts/episodes/` holds `books` and `podcasts`. Books and podcasts go in `books-and-podcasts/` unless Dana says otherwise.

`NNN` counts episodes within a series. The file holds the final script or voiceover as recorded, the caption, and the sources. Only the approved final goes in the folder: no test renders or alternate looks. The photo behind a post lives once in [`assets/photos/`](../assets/photos/) and is named in the header.

Every episode starts with this header:

```yaml
series: ai-concepts | deal-decoded | course-explainers | books | podcasts
format: video     # video | carousel
background: gradient   # gradient | photo (carousels can sit on one of my photos)
photo: ""         # assets/photos/<name>.jpg when background is photo
look: frosted     # short name of this post's design; every post gets a fresh one
number: 3
title: "Sanofi buys Insmed"
theme: business | leadership | tech | ai | m&a
date: 2026-11-24
source: "the filing, course, book or note it came from"
hook_pattern: surprising-fact   # from the tiktok-hook skill
fun_device: quiz  # humor | quiz | mystery | game | myth-vs-fact | none (engagement-playbook)
engagement_ask: comment-question   # comment-question | tag-a-friend | poll | save | none
length_s: 86      # videos: final length in seconds
slides: 6         # carousels: number of slides
status: final     # draft | final | posted
posted: ""        # date it went up, YYYY-MM-DD
tiktok: ""        # paste the link once it's posted
```

`format`, `fun_device`, `engagement_ask`, `hook_pattern`, `length_s`, `slides` and `posted` let the engagement analyst compare posts by format (does swiping beat watching?), kind of hook, length and timing. `theme` and `tiktok` are what the Dana-OS system map uses to show the video library by theme, so a TikTok link only needs adding here.

Drafts from agents (idea shortlists in `<account>/ideas/`) aren't episodes yet. A draft becomes an episode once I pick it, record it and file it here. Deal Decoded is the exception: the daily scan files every AI deal it scripts as an episode with `status: draft` and a `video-silent.mp4`, and the episode moves to `final` once I record the voiceover (`video.mp4`).
