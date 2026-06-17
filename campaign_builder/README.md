# Campaign Builder

A reusable 6-step content campaign system: feed it a campaign config (length, platforms,
posting cadence, and a hook bank) and it calculates exactly how many pieces of content are
needed, generates a fully-scripted version of every single one, and exports a ready-to-load
posting schedule.

## The 6 Steps

1. **Calculate** — exact total content volume: slots (hook-moments) x platforms, broken down
   by cadence phase and per-platform.
2. **Scripts** — every required piece gets a viral hook, full caption/post text, hashtags,
   and a visual/video direction, platform-adapted (native caption vs. Pinterest search-style
   vs. Twitter thread style).
3. **Visual finishing checklist** — one row per piece to track asset creation against the
   brand kit.
4. **Review checklist** — pre-publish QA gate (hook strength, caption fit, link present,
   hashtags, on-brand visuals, single clear CTA).
5/6. **Schedule + export** — dated, timed CSV ready to import into Buffer/Later/native
   composers. Defaults to the first week (the stated minimum) but can export the full
   campaign.

## Usage

```bash
python3 -m campaign_builder.cli --config campaigns/onemanarmy.json --schedule-weeks 1
```

Outputs land in `output/<campaign_name>/`:
- `01_volume_calculation.md`
- `02_all_content_scripts.csv` (every piece, full campaign)
- `03_visual_finishing_checklist.md`
- `04_review_checklist.md`
- `05_schedule.csv` (dated/timed, scoped to `--schedule-weeks`)

## Adding a new campaign

Copy `campaigns/onemanarmy.json` and edit:
- `affiliate_link`, `start_date`
- `cadence_phases` — list of `{label, days, posts_per_day}`, must sum to your campaign length
- `platforms` — list of `{name, max_seconds, caption_style, hashtag_count, post_times}`
- `hook_bank` — list of `{id, pillar, hook_line, body, cta, visual_direction, base_hashtags}`

The math, script generation, and scheduling all run automatically off whatever you put in
the config — no code changes needed for a new product or platform mix.
