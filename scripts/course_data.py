"""Course-specific helpers that render content from course.yml.

Used by Python cells in index.qmd (badges, registration) and
docs/evaluations.qmd (evaluation charts).
"""

from __future__ import annotations

import math
from pathlib import Path
from typing import Any

try:
    from scripts.session_overview import ROOT, load_yaml
except ModuleNotFoundError:
    from session_overview import ROOT, load_yaml

SITE_URL = "https://fs-ise.github.io/open-source-project"
CHART_COLOR = "#7253ed"


def load_course(root: Path = ROOT) -> dict[str, Any]:
    return load_yaml(root / "course.yml")


def semesters(root: Path = ROOT) -> list[dict[str, Any]]:
    items = load_course(root).get("semesters", []) or []
    return sorted(items, key=lambda s: int(s.get("id", 0)))


def rating_average(items: list[dict[str, Any]]) -> float:
    """Mean of the semester averages, truncated to one decimal."""
    if not items:
        return 0.0
    values = [float(s["evaluation_average"]) for s in items]
    return math.floor(sum(values) / len(values) * 10) / 10


def total_participants(items: list[dict[str, Any]]) -> int:
    return sum(int(s["participants"]) for s in items)


def evaluation_badges(root: Path = ROOT) -> str:
    items = semesters(root)
    rating = f"{rating_average(items):.1f}"
    students = total_participants(items)
    return "\n".join(
        [
            f"[![Evaluations](https://img.shields.io/badge/Rating-★★★★★%20({rating}%20/%205)-yellow)]"
            f"({SITE_URL}/docs/evaluations.html)",
            f"![Completion](https://img.shields.io/badge/Enrollment-{students}%20students-green)",
        ]
    )


def registration_links(root: Path = ROOT) -> str:
    """Sign-up badges for offerings with status 'active' (empty otherwise)."""
    lines = []
    for offering in load_course(root).get("offerings", []) or []:
        if str(offering.get("status", "")).strip() != "active":
            continue
        lines.append(
            f"Sign up for the course on the *{offering['platform']}* platform: "
            "[![Course Registration](https://img.shields.io/badge/Sign%20up%20-Click%20Here-blue)]"
            f"({offering['registration_url']})"
        )
    return "\n\n".join(lines)


def _line_chart(values: list[float], title: str, ylabel: str, ylim: tuple[float, float], root: Path = ROOT):
    import matplotlib.pyplot as plt

    labels = [str(s["name"]) for s in semesters(root)]
    fig, ax = plt.subplots(figsize=(7, 3.5))
    ax.plot(labels, values, color=CHART_COLOR, linewidth=4, marker="o")
    ax.set_title(title)
    ax.set_ylabel(ylabel)
    ax.set_ylim(*ylim)
    ax.grid(axis="y", alpha=0.3)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    fig.tight_layout()
    return fig


def rating_chart(root: Path = ROOT):
    values = [float(s["evaluation_average"]) for s in semesters(root)]
    return _line_chart(values, "Student rating (overall)", "Indicator (1-5)", (1, 5), root)


def participation_chart(root: Path = ROOT):
    values = [int(s["participants"]) for s in semesters(root)]
    return _line_chart(values, "Participation", "Number of students", (0, 15), root)
