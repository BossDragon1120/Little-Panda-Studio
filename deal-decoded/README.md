# Deal Decoded: M&A account

Everything for the Deal Decoded TikTok account: AI acquisitions explained for people who don't work in finance. It has its own audience, separate from the AI account, so it keeps its own numbers and lessons.

| Folder | What's in it |
|---|---|
| [`series/deal-decoded.md`](series/deal-decoded.md) | Premise, format, look and status |
| [`agents/`](agents/) | [`deal-decoded`](agents/deal-decoded.md): finds new deals each weekday and drafts scripts and silent videos |
| [`skills/`](skills/) | [`deal-decoded-script`](skills/deal-decoded-script) (talk track, deal card, caption) and [`deal-decoded-video`](skills/deal-decoded-video) (navy and lime silent video) |
| [`episodes/`](episodes/) | One `.md` per episode (talk track, deal card, caption, sources, fact check) plus a folder with the video (`video.mp4` once voiced, `video-silent.mp4` before) and `video-spec.json`. Filed automatically by the daily scan. Format: [`shared/episode-format.md`](../shared/episode-format.md) |
| [`deals.json`](deals.json) | The deal tracker data: one record per episode, newest number last. My portfolio's Deal Decoded tracker reads the same records. |
| [`metrics/`](metrics/) | This account's TikTok numbers. Format: [`shared/metrics-format.md`](../shared/metrics-format.md) |
| [`insights.md`](insights.md) | What's working on this account |
| [`reports/`](reports/) | Weekly engagement reports |

Hooks, the engagement playbook, the producer and the analyst come from [`shared/`](../shared/).

**Install in Claude Code:** `/plugin install deal-decoded@little-panda-studio` (plus `little-panda-studio` for the shared skills).
