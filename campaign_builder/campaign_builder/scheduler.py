import csv

from .models import ContentPiece


def export_schedule_csv(pieces: list[ContentPiece], path: str, week_limit: int | None = None) -> int:
    """Step 5/6: export a ready-to-load posting schedule.

    week_limit=1 restricts to the first 7 days (the user's stated minimum).
    Returns number of rows written.
    """
    filtered = [p for p in pieces if week_limit is None or p.day <= week_limit * 7]
    filtered.sort(key=lambda p: (p.day, p.time, p.platform))

    fieldnames = [
        "day",
        "date",
        "time",
        "platform",
        "hook_id",
        "hook_line",
        "caption",
        "hashtags",
        "visual_direction",
        "affiliate_link",
        "status",
    ]

    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for p in filtered:
            writer.writerow(
                {
                    "day": p.day,
                    "date": p.date,
                    "time": p.time,
                    "platform": p.platform,
                    "hook_id": p.hook_id,
                    "hook_line": p.hook_line,
                    "caption": p.caption,
                    "hashtags": p.hashtags,
                    "visual_direction": p.visual_direction,
                    "affiliate_link": p.affiliate_link,
                    "status": p.status,
                }
            )

    return len(filtered)
