import argparse
import csv
import os

from .calculator import calculate, render_summary_md
from .config_loader import load_campaign
from .content_generator import generate_all_pieces
from .finishing import render_review_checklist_md, render_visual_checklist_md
from .scheduler import export_schedule_csv


def main():
    parser = argparse.ArgumentParser(description="Content Campaign Builder")
    parser.add_argument("--config", required=True, help="Path to campaign JSON config")
    parser.add_argument("--out", default="output", help="Output directory")
    parser.add_argument(
        "--schedule-weeks",
        type=int,
        default=1,
        help="How many weeks to export in the schedule CSV (default: 1, the minimum)",
    )
    args = parser.parse_args()

    config = load_campaign(args.config)
    out_dir = os.path.join(args.out, config.name.lower().replace(" ", "_"))
    os.makedirs(out_dir, exist_ok=True)

    # Step 1: calculate volume
    calc = calculate(config)
    summary_path = os.path.join(out_dir, "01_volume_calculation.md")
    with open(summary_path, "w") as f:
        f.write(render_summary_md(calc))
    print(f"[1/6] Volume calculated -> {summary_path}")
    print(f"      Total pieces required: {calc['total_pieces']}")

    # Step 2: generate every script (hook, caption, hashtags, visual)
    pieces = generate_all_pieces(config)
    all_scripts_path = os.path.join(out_dir, "02_all_content_scripts.csv")
    with open(all_scripts_path, "w", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "day", "date", "time", "slot_in_day", "platform", "hook_id", "hook_line",
                "caption", "hashtags", "visual_direction", "affiliate_link", "status",
            ],
        )
        writer.writeheader()
        for p in pieces:
            writer.writerow(vars(p))
    print(f"[2/6] {len(pieces)} scripts generated -> {all_scripts_path}")

    # Step 3: visual finishing checklist (week 1 by default, matches user's minimum)
    visual_path = os.path.join(out_dir, "03_visual_finishing_checklist.md")
    with open(visual_path, "w") as f:
        f.write(render_visual_checklist_md(pieces, week_limit=args.schedule_weeks))
    print(f"[3/6] Visual checklist -> {visual_path}")

    # Step 4: review checklist
    review_path = os.path.join(out_dir, "04_review_checklist.md")
    with open(review_path, "w") as f:
        f.write(render_review_checklist_md(pieces, week_limit=args.schedule_weeks))
    print(f"[4/6] Review checklist -> {review_path}")

    # Step 5/6: schedule + export
    schedule_path = os.path.join(out_dir, "05_schedule.csv")
    n = export_schedule_csv(pieces, schedule_path, week_limit=args.schedule_weeks)
    print(f"[5/6] Schedule exported ({n} rows, {args.schedule_weeks} week(s)) -> {schedule_path}")
    print("[6/6] Ready to load into your scheduler (Buffer/Later/native composer).")


if __name__ == "__main__":
    main()
