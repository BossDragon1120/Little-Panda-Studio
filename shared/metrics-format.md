# Metrics

TikTok numbers for each video, one snapshot file per reading: `<account>/metrics/YYYY-MM-DD.csv` (the day the numbers were read). Never edit an old snapshot; add a new file instead, so trends over time stay visible.

Start from [`template.csv`](metrics-template.csv). One row per video:

| Column | What goes in it |
|---|---|
| `episode` | The episode file name without `.md`, e.g. `2026-11-24-003-sanofi-insmed`. For a post that has no episode file yet, a short slug (e.g. `multiplayer`); file it later and rename the slug in the next snapshot. |
| `post` | The post's name as Dana calls it, so anyone can tell which TikTok it is |
| `format` | `video` or `carousel` (blank if unsure) |
| `captured` | The date you read the numbers, `YYYY-MM-DD` |
| `views` | Video views |
| `likes`, `comments`, `shares`, `saves` | As TikTok Studio shows them (saves may be called favorites) |
| `avg_watch_s` | Average watch time, in seconds |
| `full_watch_pct` | Percentage who watched the full video, e.g. `18` |
| `new_followers` | New followers from this video |

**Quick log from Dana:** when Dana sends numbers in chat ("drift 3 likes, PQC 1 like 2 bookmarks"), write them into a new snapshot as given: bookmarks go in `saves`, anything she didn't mention stays empty or 0 as she said it, and never guess views.

The first snapshot, [`2026-12-07.csv`](../little-panda-ai/metrics/2026-12-07.csv), has likes, comments and saves for 17 posts but no views yet.

Leave a cell empty if TikTok doesn't show that number (watch-time numbers may not exist for photo carousels). Type numbers without thousands separators (`1234`, not `1,234`); `1.2K` style is fine.

The [`engagement-report`](skills/engagement-report/SKILL.md) skill and the [`engagement-analyst`](agents/engagement-analyst.md) agent read these files.
