#!/usr/bin/env python3
"""
Radar (spider) chart generator for Research Question Assessment scores.
Usage: python3 scripts/radar_chart.py --scores 1,3,1,4,1,0,1 --title "Paper Title" --output output.png
"""

import argparse
import math
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
from pathlib import Path


DIMENSIONS = [
    "Public Health\nInterest",
    "Clinical\nSignificance",
    "Population\nApplicability",
    "Novelty of\nIntervention",
    "Disease\nBurden",
    "Standard of Care\nComparison",
    "Endpoint\nStrength",
]

# Color zones for the filled background rings
ZONE_COLORS = {
    "red": "#FEE2E2",      # 0-1
    "yellow": "#FEF9C3",   # 2-3
    "green": "#DCFCE7",    # 4-5
}


def make_radar_chart(scores, title="Research Question Assessment", output_path=None, total_score=None):
    """Generate a radar/spider chart for 7-dimension scores."""
    n = len(DIMENSIONS)
    angles = np.linspace(0, 2 * math.pi, n, endpoint=False).tolist()
    angles += angles[:1]  # close the polygon

    scores_closed = scores + scores[:1]

    fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(polar=True))

    # Draw background zone rings
    for r in range(6):
        if r <= 1:
            color = ZONE_COLORS["red"]
        elif r <= 3:
            color = ZONE_COLORS["yellow"]
        else:
            color = ZONE_COLORS["green"]
        ax.fill_between(
            np.linspace(0, 2 * math.pi, 100),
            r, r + 1,
            alpha=0.3,
            color=color,
            zorder=0,
        )

    # Draw grid lines
    for r in range(1, 6):
        ax.plot(
            np.linspace(0, 2 * math.pi, 100),
            [r] * 100,
            color="#D1D5DB",
            linewidth=0.5,
            zorder=1,
        )

    # Plot scores
    ax.plot(angles, scores_closed, color="#2563EB", linewidth=2.5, zorder=3)
    ax.fill(angles, scores_closed, color="#2563EB", alpha=0.15, zorder=2)

    # Plot score points
    ax.scatter(angles[:-1], scores, color="#2563EB", s=80, zorder=4)

    # Add score labels next to each point
    for angle, score, label in zip(angles[:-1], scores, DIMENSIONS):
        ax.annotate(
            str(score),
            xy=(angle, score),
            xytext=(8, 8),
            textcoords="offset points",
            fontsize=12,
            fontweight="bold",
            color="#1E40AF",
            zorder=5,
        )

    # Configure axes
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(DIMENSIONS, fontsize=10, fontweight="medium")
    ax.set_ylim(0, 5)
    ax.set_yticks([1, 2, 3, 4, 5])
    ax.set_yticklabels(["1", "2", "3", "4", "5"], fontsize=8, color="#6B7280")

    # Title
    total = total_score if total_score is not None else sum(scores)
    ax.set_title(
        f"{title}\nTotal Score: {total}/35",
        fontsize=14,
        fontweight="bold",
        pad=30,
    )

    # Legend
    legend_patches = [
        mpatches.Patch(color=ZONE_COLORS["green"], alpha=0.5, label="Strong (4-5)"),
        mpatches.Patch(color=ZONE_COLORS["yellow"], alpha=0.5, label="Moderate (2-3)"),
        mpatches.Patch(color=ZONE_COLORS["red"], alpha=0.5, label="Weak (0-1)"),
    ]
    ax.legend(
        handles=legend_patches,
        loc="lower right",
        bbox_to_anchor=(1.25, -0.05),
        fontsize=9,
    )

    plt.tight_layout()

    if output_path:
        fig.savefig(output_path, dpi=150, bbox_inches="tight", facecolor="white")
        print(f"Chart saved to: {output_path}")
    else:
        plt.show()

    plt.close(fig)
    return output_path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate a radar chart for RQ assessment scores.")
    parser.add_argument("--scores", required=True, help="Comma-separated scores for 7 dimensions (e.g., 1,3,1,4,1,0,1)")
    parser.add_argument("--title", default="Research Question Assessment", help="Chart title (paper name)")
    parser.add_argument("--output", default="rq-radar.png", help="Output file path")
    args = parser.parse_args()

    scores = [int(s) for s in args.scores.split(",")]
    if len(scores) != 7:
        print(f"ERROR: Expected 7 scores, got {len(scores)}")
        exit(1)

    make_radar_chart(scores, title=args.title, output_path=args.output)
