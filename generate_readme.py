
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
PROGRESS_FILE = ROOT / "progress.json"
README_FILE = ROOT / "README.md"


def generate_readme():
    with PROGRESS_FILE.open(encoding="utf-8") as file:
        data = json.load(file)

    year = data["year"]
    total_days = data.get("total_days", 12)
    total_stars = total_days * 2

    days = {
        day: data["days"].get(str(day), 0)
        for day in range(1, total_days + 1)
    }

    # Validate progress
    for day, stars in days.items():
        if type(stars) is not int or stars not in (0, 1, 2):
            raise ValueError(f"Invalid star count for day {day}")

    # Calculate statistics
    collected_stars = sum(days.values())
    completed_days = sum(stars == 2 for stars in days.values())
    percentage = collected_stars / total_stars * 100

    # Generate progress bar
    bar_length = total_stars
    filled = round(collected_stars / total_stars * bar_length)

    progress_bar = (
        "█" * filled +
        "░" * (bar_length - filled)
    )

    # Generate header
    lines = [
        '<div align="center">',
        "",
        f"# 🎄 Advent of Code {year}",
        "",
        f"**{total_days} days · {total_stars} stars**",
        "",
        f"![Stars](https://img.shields.io/badge/"
        f"Stars-{collected_stars}%2F{total_stars}-gold)",
        f"![Completed](https://img.shields.io/badge/"
        f"Completed-{completed_days}%2F{total_days}-green)",
        "",
        f"[Advent of Code](https://adventofcode.com/{year})",
        "",
        "</div>",
        "",
        "---",
        "",
        "## Overall Progress",
        "",
        f"**{collected_stars} / {total_stars} stars**",
        "",
        f"`{progress_bar}` **{percentage:.1f}%**",
        "",
        "## Advent Calendar",
        ""
    ]

    # Generate calendar
    columns = 6

    for start in range(1, total_days + 1, columns):
        group = list(range(
            start,
            min(start + columns, total_days + 1)
        ))

        headers = [
            f"[{day:02d}]"
            f"(https://adventofcode.com/{year}/day/{day})"
            for day in group
        ]

        stars = [
            "★" * days[day] + "☆" * (2 - days[day])
            for day in group
        ]

        lines.extend([
            "| " + " | ".join(headers) + " |",
            "| " + " | ".join([":---:"] * len(group)) + " |",
            "| " + " | ".join(stars) + " |",
            ""
        ])

    # Generate solutions table
    lines.extend([
        "## Daily Solutions",
        "",
        "| Day | Part 1 | Part 2 | Solution |",
        "|:---|:---:|:---:|:---|"
    ])

    for day, stars in days.items():
        part1 = "⭐" if stars >= 1 else "☆"
        part2 = "⭐" if stars == 2 else "☆"

        puzzle = (
            f"[Day {day:02d}]"
            f"(https://adventofcode.com/{year}/day/{day})"
        )

        folder = f"day{day:02d}"

        solution = (
            f"[View solution](./{folder}/)"
            if (ROOT / folder).is_dir()
            else "—"
        )

        lines.append(
            f"| {puzzle} | {part1} | {part2} | {solution} |"
        )

    # Generate footer
    lines.extend([
        "",
        "---",
        "",
        '<div align="center">',
        "",
        "Happy coding and Merry Christmas! 🎄",
        "",
        "</div>",
        ""
    ])

    README_FILE.write_text(
        "\n".join(lines),
        encoding="utf-8"
    )

    print(f"README generated: {collected_stars}/{total_stars} stars")


if __name__ == "__main__":
    generate_readme()
