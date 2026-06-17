from .models import CampaignConfig


def calculate(config: CampaignConfig) -> dict:
    """Step 1: exact content-volume math for the campaign.

    Total pieces = sum over days(posts_per_day) * number of platforms,
    because each "slot" (one hook concept) is rendered once per platform.
    """
    num_platforms = len(config.platforms)
    day_counter = 0
    phase_breakdown = []
    total_slots = 0

    for phase in config.cadence_phases:
        slots_in_phase = phase.days * phase.posts_per_day
        pieces_in_phase = slots_in_phase * num_platforms
        total_slots += slots_in_phase
        phase_breakdown.append(
            {
                "label": phase.label,
                "days": phase.days,
                "posts_per_day": phase.posts_per_day,
                "slots_in_phase": slots_in_phase,
                "pieces_in_phase": pieces_in_phase,
                "day_range": (day_counter + 1, day_counter + phase.days),
            }
        )
        day_counter += phase.days

    total_pieces = total_slots * num_platforms

    per_platform = {
        platform.name: total_slots for platform in config.platforms
    }

    return {
        "campaign_name": config.name,
        "length_days": config.length_days,
        "num_platforms": num_platforms,
        "platform_names": [p.name for p in config.platforms],
        "total_slots": total_slots,
        "total_pieces": total_pieces,
        "per_platform_pieces": per_platform,
        "phase_breakdown": phase_breakdown,
        "unique_hooks_available": len(config.hook_bank),
        "hook_reuse_factor": round(total_slots / max(len(config.hook_bank), 1), 2),
    }


def render_summary_md(calc: dict) -> str:
    lines = [
        f"# Campaign Volume Calculation — {calc['campaign_name']}",
        "",
        f"- **Length:** {calc['length_days']} days",
        f"- **Platforms ({calc['num_platforms']}):** {', '.join(calc['platform_names'])}",
        f"- **Total content slots (unique hook-moments):** {calc['total_slots']}",
        f"- **Total content pieces to produce (slots x platforms):** {calc['total_pieces']}",
        f"- **Hooks available in bank:** {calc['unique_hooks_available']} "
        f"(each reused ~{calc['hook_reuse_factor']}x across the campaign)",
        "",
        "## Per-Platform Piece Count",
    ]
    for platform, count in calc["per_platform_pieces"].items():
        lines.append(f"- **{platform}:** {count} pieces")

    lines += ["", "## Phase Breakdown"]
    for phase in calc["phase_breakdown"]:
        d0, d1 = phase["day_range"]
        lines.append(
            f"- **{phase['label']}** (Days {d0}-{d1}, {phase['days']} days): "
            f"{phase['posts_per_day']}x/day -> {phase['slots_in_phase']} slots -> "
            f"{phase['pieces_in_phase']} total pieces across all platforms"
        )

    return "\n".join(lines) + "\n"
