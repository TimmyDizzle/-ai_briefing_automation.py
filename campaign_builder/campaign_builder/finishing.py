from .models import ContentPiece


def render_visual_checklist_md(pieces: list[ContentPiece], week_limit: int | None = 1) -> str:
    """Step 3: visual/style finishing checklist, one row per piece."""
    filtered = [p for p in pieces if week_limit is None or p.day <= week_limit * 7]
    lines = [
        "# Visual Finishing Checklist",
        "",
        "Brand kit: black/near-black background, orange (#FF6B00) accent, bold white sans-serif.",
        "Use dashboard screen-recordings / stat-card screenshots from the sales page wherever the hook references proof (GitHub stars, OpenRouter rank, testimonials).",
        "",
        "| Day | Platform | Hook | Visual Direction | Asset Built? | On-Brand Check? |",
        "|---|---|---|---|---|---|",
    ]
    for p in filtered:
        lines.append(
            f"| {p.day} | {p.platform} | {p.hook_id} | {p.visual_direction} | [ ] | [ ] |"
        )
    return "\n".join(lines) + "\n"


def render_review_checklist_md(pieces: list[ContentPiece], week_limit: int | None = 1) -> str:
    """Step 4: pre-publish review checklist."""
    filtered = [p for p in pieces if week_limit is None or p.day <= week_limit * 7]
    lines = [
        "# Pre-Publish Review Checklist",
        "",
        "Run every piece through this before it gets scheduled:",
        "- [ ] Hook lands in first 1-2 seconds (no slow intro)",
        "- [ ] Caption matches platform style (thread/search/native)",
        "- [ ] Affiliate link present and correct",
        "- [ ] Hashtags fit platform norms (count + relevance)",
        "- [ ] Visual on-brand (colors, tone, no typos in overlay text)",
        "- [ ] CTA is clear and singular (one action, not three)",
        "",
        "| Day | Platform | Hook | Caption Approved? | Visual Approved? | Ready to Schedule? |",
        "|---|---|---|---|---|---|",
    ]
    for p in filtered:
        lines.append(f"| {p.day} | {p.platform} | {p.hook_id} | [ ] | [ ] | [ ] |")
    return "\n".join(lines) + "\n"
