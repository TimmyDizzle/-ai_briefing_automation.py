from datetime import datetime, timedelta

from .models import CampaignConfig, ContentPiece


def _build_caption(hook, config: CampaignConfig, platform_style: str) -> str:
    base = f"{hook.hook_line}\n\n{hook.body}\n\n{hook.cta}"
    if platform_style == "thread":
        base += f"\n\nFull breakdown + link: {config.affiliate_link}"
    elif platform_style == "search":
        base += f"\n\nSave this. Link in bio / pin description: {config.affiliate_link}"
    else:
        base += f"\n\nLink in bio. ({config.affiliate_link})"
    return base


def _build_hashtags(hook, platform) -> str:
    tags = list(hook.base_hashtags)
    n = platform.hashtag_count
    return " ".join(tags[:n]) if n else " ".join(tags)


def generate_all_pieces(config: CampaignConfig) -> list[ContentPiece]:
    """Step 2: generate every script (hook, caption, hashtags, visual) needed.

    Cycles through config.hook_bank round-robin so hooks repeat predictably
    once exhausted, weighted toward early-campaign pillars first.
    """
    pieces: list[ContentPiece] = []
    hook_cycle_index = 0
    current_date = datetime.strptime(config.start_date, "%Y-%m-%d")
    day_number = 0

    for phase in config.cadence_phases:
        for _ in range(phase.days):
            day_number += 1
            date_str = current_date.strftime("%Y-%m-%d")

            for slot_in_day in range(phase.posts_per_day):
                hook = config.hook_bank[hook_cycle_index % len(config.hook_bank)]
                hook_cycle_index += 1

                for platform in config.platforms:
                    time_idx = slot_in_day % len(platform.post_times)
                    post_time = platform.post_times[time_idx]

                    caption = _build_caption(hook, config, platform.caption_style)
                    hashtags = _build_hashtags(hook, platform)
                    visual = f"[{platform.name}] {hook.visual_direction}"
                    if platform.max_seconds:
                        visual += f" (cut to under {platform.max_seconds}s)"

                    pieces.append(
                        ContentPiece(
                            day=day_number,
                            date=date_str,
                            time=post_time,
                            slot_in_day=slot_in_day + 1,
                            platform=platform.name,
                            hook_id=hook.id,
                            hook_line=hook.hook_line,
                            caption=caption,
                            hashtags=hashtags,
                            visual_direction=visual,
                            affiliate_link=config.affiliate_link,
                        )
                    )
            current_date += timedelta(days=1)

    return pieces
