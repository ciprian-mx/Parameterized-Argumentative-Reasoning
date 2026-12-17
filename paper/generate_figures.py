"""Generate publication-grade vector PDF (and PNG preview) figures for the PART 2027 paper.

All numbers are loaded directly from verified experiment artifacts (or exact official
PART 2027 leaderboard data as of 17 Dec 2026, 11:11 UTC+01:00).

Outputs (under paper/figures/):
    fig1_architecture.pdf / .png   Neuro-symbolic pipeline of frozen commit 917843e
    fig2_leaderboard.pdf  / .png   Official PART 2027 leaderboard & set degradation
    fig3_robustness.pdf   / .png   Pre-test dual-suite stress & post-submission ablation
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import matplotlib as mpl
import matplotlib.patches as patches
import matplotlib.pyplot as plt
import numpy as np

PAPER_DIR = Path(__file__).resolve().parent
REPO_DIR = PAPER_DIR.parent
FIG_DIR = PAPER_DIR / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

# Global ACL-conforming typography (Times / serif, compact publication sizing)
mpl.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "DejaVu Serif", "Liberation Serif"],
    "mathtext.fontset": "stix",
    "font.size": 8.5,
    "axes.titlesize": 9.0,
    "axes.labelsize": 8.5,
    "xtick.labelsize": 7.8,
    "ytick.labelsize": 7.8,
    "legend.fontsize": 7.5,
    "axes.linewidth": 0.7,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.04,
})

# Colorblind-safe academic palette
NAVY = "#0B2545"
BLUE = "#0072B2"
ORANGE = "#D55E00"
TEAL = "#009E73"
PURPLE = "#7E57C2"
GRAY = "#9AA5B1"
LIGHT_GRAY = "#E6EBF0"
SOFT_BLUE = "#EBF3FA"
SOFT_ORANGE = "#FDF0E8"
SOFT_TEAL = "#E8F6F1"
SOFT_PURPLE = "#F3EFFA"


def save(fig: plt.Figure, stem: str) -> None:
    fig.savefig(FIG_DIR / f"{stem}.pdf")
    fig.savefig(FIG_DIR / f"{stem}.png", dpi=300)
    plt.close(fig)
    print(f"Saved {stem}.pdf and {stem}.png")


# ---------------------------------------------------------------------------
# Figure 1: Neuro-symbolic pipeline architecture (commit 917843e)
# ---------------------------------------------------------------------------
def make_fig1_architecture() -> None:
    fig, ax = plt.subplots(figsize=(6.45, 2.42))
    ax.set_xlim(0, 108)
    ax.set_ylim(0, 44)
    ax.axis("off")

    def box(x, y, w, h, title, body, fc, ec, title_color=NAVY, lw=1.0, title_fs=6.35, body_fs=5.75):
        rect = patches.FancyBboxPatch(
            (x, y), w, h,
            boxstyle="round,pad=0.35,rounding_size=1.3",
            facecolor=fc, edgecolor=ec, linewidth=lw,
        )
        ax.add_patch(rect)
        ax.text(x + w / 2, y + h - 1.4, title, ha="center", va="top",
                fontsize=title_fs, fontweight="bold", color=title_color)
        ax.text(x + w / 2, y + h - 4.8, body, ha="center", va="top",
                fontsize=body_fs, color="#222222", linespacing=1.22)

    def arrow(x1, y1, x2, y2, color=NAVY, ls="-", lw=1.0, rad=0.0):
        ax.annotate(
            "", xy=(x2, y2), xytext=(x1, y1),
            arrowprops=dict(
                arrowstyle="-|>,head_length=0.42,head_width=0.26",
                color=color, lw=lw, linestyle=ls,
                connectionstyle=f"arc3,rad={rad}",
            ),
        )

    # Top row: 5 pipeline stages (y = 24.0..42.0)
    box(0.8, 24.0, 16.2, 18.0,
        "1. Puzzle Input",
        "Rule + testimonies\n+ final question\n(binary & multi-\nlabel prompts)",
        "#F7F9FB", "#6C7A89")

    box(20.0, 24.0, 18.2, 18.0,
        "2. Segmentation",
        "Layout-agnostic split\n(rule, testimony lines,\nquestion); deduplicate\nacross both prompts",
        SOFT_BLUE, BLUE)

    box(41.2, 24.0, 22.8, 18.0,
        "3. Local LLM Extraction",
        "Qwen3.5-4B (4.66B, T=0)\n1 line + rule + 6 few-shot\nConstrained JSON schema:\n{\"speaker\", \"attacks\"}",
        SOFT_ORANGE, ORANGE, title_color="#9A3E00", lw=1.3)

    box(67.0, 24.0, 18.8, 18.0,
        "4. Alignment & Graph",
        "Edit-dist name align\nWitnesses = speakers\nDrop non-witness\ntargets -> G = (A, R)",
        SOFT_BLUE, BLUE)

    box(88.8, 24.0, 18.4, 18.0,
        "5. Grounded Solver",
        "Fixed-point labelling\n(Dung, 1995):\nIN / OUT / UNDEC\n(depth-independent)",
        SOFT_TEAL, TEAL, title_color="#00664B", lw=1.2)

    arrow(17.4, 33.0, 19.6, 33.0)
    arrow(38.6, 33.0, 40.8, 33.0)
    arrow(64.4, 33.0, 66.6, 33.0)
    arrow(86.2, 33.0, 88.4, 33.0)

    # Bottom-left: concise running example cleanly fitted inside box (x=0.8..58.0, y=1.5..18.5)
    ex = patches.FancyBboxPatch(
        (0.8, 1.5), 57.2, 17.0,
        boxstyle="round,pad=0.35,rounding_size=1.3",
        facecolor="#FAFBFC", edgecolor="#BDC6D0", linewidth=0.85, linestyle="--",
    )
    ax.add_patch(ex)
    ax.text(2.4, 17.4, "Running Example (attack chain depth 3):",
            fontsize=6.55, fontweight="bold", color=NAVY, va="top")
    ax.text(2.4, 13.7,
            "Graph:   Aria → Aidan → Sophia → Grayson ← Brooklyn\n"
            "Fact:    Grayson says \"the account was hacked\"\n"
            "Labels:  Aria, Brooklyn (IN) → Aidan (OUT) → Sophia (IN) → Grayson (OUT)\n"
            "Output:  Task 2 = [Aria, Brooklyn, Sophia]   |   Task 1 = \"no\"",
            fontsize=5.35, color="#2C353D", va="top", linespacing=1.35)

    # Bottom-middle: Task 1 Query Matcher (x=61.4..84.8, y=1.5..16.2)
    box(61.4, 1.5, 23.4, 14.7,
        "Task 1 Query Matcher",
        "Token containment (|S|>=2)\nUncertain -> Stage-2 LLM\n(enum over <=10k chars)",
        SOFT_PURPLE, PURPLE, title_color="#4A2F7A", title_fs=6.6, body_fs=5.7)

    # Bottom-right: Task 2 and Task 1 output cards (x=88.8..107.2)
    box(88.8, 10.6, 18.4, 7.8,
        "Task 2 Output",
        "All IN witnesses",
        SOFT_TEAL, TEAL, title_color="#00664B", title_fs=6.6, body_fs=5.7)
    box(88.8, 1.5, 18.4, 7.8,
        "Task 1 Output",
        "\"yes\" iff any speaker IN",
        SOFT_PURPLE, PURPLE, title_color="#4A2F7A", title_fs=6.6, body_fs=5.7)

    # Clean non-crossing bottom routing arrows
    # Segmentation -> Task 1 Query Matcher (runs cleanly through corridor y=19..23)
    ax.annotate(
        "", xy=(71.5, 16.6), xytext=(29.1, 23.6),
        arrowprops=dict(
            arrowstyle="-|>,head_length=0.42,head_width=0.26",
            color=PURPLE, lw=0.95, linestyle=":",
            connectionstyle="arc3,rad=0.06",
        ),
    )
    ax.text(51.5, 20.4, "binary question + testimony lines",
            fontsize=6.1, color=PURPLE, ha="center", va="center",
            bbox=dict(boxstyle="square,pad=0.1", fc="white", ec="none", alpha=0.85))

    # Solver -> Task 2 Output (direct downward)
    arrow(98.0, 23.6, 98.0, 18.8, color=TEAL, lw=1.1)
    # Solver -> Task 1 Query Matcher (routes down along x=86.8 left of Task 2 box)
    ax.plot([90.5, 86.8, 86.8], [23.6, 20.6, 7.6], color=TEAL, ls="--", lw=0.9)
    arrow(86.8, 7.6, 88.4, 6.2, color=TEAL, ls="--", lw=0.9)
    ax.text(85.9, 19.6, "IN set", fontsize=5.8, color="#00664B", ha="right", va="bottom")

    # Task 1 Query Matcher -> Task 1 Output
    arrow(85.2, 4.6, 88.4, 4.6, color=PURPLE, lw=1.1)

    save(fig, "fig1_architecture")


# ---------------------------------------------------------------------------
# Official PART 2027 leaderboard data (exact values from argpart.github.io/leaderboard.html
# as of 17 December 2026, 11:11 UTC+01:00)
# Format: (rank_or_None, team, run, flag, s3_primary, s3_secondary, all_sets, s1, s2)
# ---------------------------------------------------------------------------
T1_LEADERBOARD = [
    (None, "Kabir Raj Singh", 2, "dagger", 1.000, 1.000, 1.000, 1.000, 1.000),
    (None, "Toulmin", 3, "dagger", 1.000, 1.000, 1.000, 1.000, 1.000),
    (1, "spIRIT", 1, "", 0.985, 0.989, 0.995, 1.000, 1.000),
    (None, "Pazabol", 1, "dagger", 0.983, 0.987, 0.994, 1.000, 0.998),
    (None, "ZJU JusAI", 1, "dagger", 0.982, 0.986, 0.994, 1.000, 1.000),
    (2, "SampleSizeOne", 1, "", 0.967, 0.975, 0.989, 1.000, 1.000),
    (3, "dugongs", 2, "", 0.940, 0.954, 0.980, 1.000, 1.000),
    (3, "Sieve", 1, "", 0.940, 0.954, 0.980, 1.000, 1.000),
    (5, "Policelab UU", 1, "", 0.935, 0.950, 0.978, 1.000, 1.000),
    (None, "FallacyFighters", 2, "ddagger", 0.932, 0.948, 0.977, 1.000, 1.000),
    (None, "AIKHEMIST", 3, "ddagger", 0.926, 0.943, 0.975, 1.000, 1.000),
    (6, "Policelab UU", 2, "", 0.922, 0.939, 0.974, 1.000, 1.000),
    (7, "dugongs", 3, "", 0.919, 0.938, 0.973, 1.000, 1.000),
    (None, "AIKHEMIST", 1, "ddagger", 0.904, 0.923, 0.967, 1.000, 1.000),
    (None, "AIKHEMIST", 2, "ddagger", 0.903, 0.922, 0.966, 1.000, 1.000),
    (8, "Kabir Raj Singh", 1, "", 0.901, 0.928, 0.966, 1.000, 0.991),
    (9, "Synth", 1, "", 0.882, 0.917, 0.961, 1.000, 0.991),
    (10, "FBK-NLP", 3, "", 0.879, 0.915, 0.960, 1.000, 0.989),
    (11, "Archeology", 1, "", 0.874, 0.909, 0.956, 1.000, 0.983),
    (12, "Monologos", 2, "", 0.870, 0.896, 0.946, 1.000, 0.957),
    (12, "Monologos", 3, "", 0.870, 0.896, 0.946, 1.000, 0.957),
    (14, "Toulmin", 1, "", 0.866, 0.898, 0.950, 1.000, 0.974),
    (None, "DATAmundi", 1, "ddagger", 0.854, 0.874, 0.925, 1.000, 0.884),
    (15, "FBK-NLP", 1, "", 0.851, 0.894, 0.949, 1.000, 0.985),
    (16, "spIRIT", 2, "", 0.849, 0.901, 0.955, 1.000, 1.000),
    (17, "FallacyFighters", 3, "", 0.847, 0.894, 0.952, 1.000, 1.000),
    (18, "FBK-NLP", 2, "", 0.809, 0.864, 0.937, 1.000, 0.989),
    (19, "ArgGrounded", 1, "", 0.800, 0.853, 0.935, 1.000, 0.998),
    (None, "Trust Issues", 1, "ddagger", 0.777, 0.826, 0.924, 1.000, 0.996),
    (20, "Monologos", 1, "", 0.748, 0.809, 0.890, 1.000, 0.871),
    (21, "Mohamedbasem", 2, "", 0.737, 0.772, 0.894, 0.995, 0.953),
    (22, "Mohamedbasem", 3, "", 0.725, 0.758, 0.886, 0.988, 0.951),
    (23, "Argmining_GIU", 1, "", 0.723, 0.792, 0.875, 0.989, 0.862),
    (23, "Argmining_GIU", 2, "", 0.723, 0.792, 0.885, 1.000, 0.885),
    (23, "Argmining_GIU", 3, "", 0.723, 0.792, 0.877, 0.989, 0.871),
    (26, "Mohamedbasem", 1, "", 0.722, 0.757, 0.884, 0.987, 0.951),
    (27, "TTLAB", 1, "", 0.706, 0.778, 0.891, 1.000, 0.943),
    (28, "spIRIT", 3, "", 0.705, 0.797, 0.832, 0.905, 0.825),
    (None, "FallacyFighters", 1, "ddagger", 0.681, 0.821, 0.915, 1.000, 1.000),
    (29, "Kabir Raj Singh", 3, "", 0.671, 0.744, 0.818, 0.920, 0.816),
    (None, "Trust Issues", 3, "ddagger", 0.669, 0.773, 0.890, 1.000, 0.966),
    (None, "Trust Issues", 2, "ddagger", 0.666, 0.772, 0.888, 1.000, 0.961),
    (30, "KG", 3, "", 0.643, 0.718, 0.850, 0.983, 0.899),
    (31, "UTV_AP", 2, "", 0.643, 0.790, 0.897, 1.000, 0.983),
    (32, "KG", 1, "", 0.631, 0.710, 0.856, 0.988, 0.932),
    (33, "KG", 2, "", 0.618, 0.702, 0.843, 0.983, 0.899),
    (34, "ArgSib", 1, "", 0.609, 0.721, 0.874, 1.000, 0.996),
    (35, "MaheerH", 3, "", 0.599, 0.661, 0.818, 0.999, 0.800),
    (36, "Toulmin", 2, "", 0.597, 0.681, 0.819, 0.988, 0.808),
    (37, "dugongs", 1, "", 0.554, 0.568, 0.826, 1.000, 0.973),
    (38, "dind-uoa", 1, "", 0.544, 0.569, 0.813, 1.000, 0.915),
    (39, "dind-uoa", 2, "", 0.532, 0.561, 0.809, 0.999, 0.921),
    (40, "UTV_AP", 1, "star", 0.498, 0.389, 0.862, 1.000, 0.978),
    (41, "WeLLM", 1, "", 0.494, 0.723, 0.811, 0.984, 0.782),
    (41, "WeLLM", 2, "", 0.494, 0.723, 0.819, 1.000, 0.782),
    (43, "ArgGrounded", 2, "", 0.459, 0.745, 0.870, 1.000, 0.981),
    (None, "MaheerH", 2, "ddagger", 0.450, 0.459, 0.455, 0.519, 0.392),
    (44, "ArgGrounded", 3, "", 0.435, 0.746, 0.866, 1.000, 0.969),
    (45, "MaheerH", 1, "", 0.429, 0.430, 0.426, 0.485, 0.361),
]

T2_LEADERBOARD = [
    (None, "Kabir Raj Singh", 2, "dagger", 1.000, 1.000, 1.000, 1.000, 1.000),
    (None, "Toulmin", 3, "dagger", 1.000, 1.000, 1.000, 1.000, 1.000),
    (1, "spIRIT", 1, "", 0.978, 0.995, 0.992, 1.000, 0.999),
    (None, "Pazabol", 1, "dagger", 0.976, 0.993, 0.989, 1.000, 0.992),
    (None, "ZJU JusAI", 1, "dagger", 0.963, 0.988, 0.988, 1.000, 1.000),
    (2, "SampleSizeOne", 1, "", 0.934, 0.982, 0.978, 1.000, 1.000),
    (None, "AIKHEMIST", 3, "ddagger", 0.838, 0.950, 0.945, 1.000, 0.997),
    (3, "dugongs", 3, "", 0.833, 0.948, 0.944, 1.000, 1.000),
    (4, "Kabir Raj Singh", 1, "", 0.829, 0.945, 0.939, 1.000, 0.988),
    (5, "Archeology", 1, "", 0.828, 0.960, 0.930, 1.000, 0.961),
    (None, "AIKHEMIST", 2, "ddagger", 0.816, 0.932, 0.939, 1.000, 1.000),
    (6, "dugongs", 2, "", 0.815, 0.953, 0.938, 1.000, 1.000),
    (6, "Sieve", 1, "", 0.815, 0.953, 0.938, 1.000, 1.000),
    (8, "Policelab UU", 1, "", 0.808, 0.952, 0.936, 0.999, 1.000),
    (None, "AIKHEMIST", 1, "ddagger", 0.805, 0.930, 0.934, 1.000, 0.997),
    (None, "DATAmundi", 1, "ddagger", 0.801, 0.939, 0.734, 1.000, 0.400),
    (None, "FallacyFighters", 2, "ddagger", 0.780, 0.919, 0.927, 1.000, 1.000),
    (9, "Monologos", 2, "", 0.692, 0.909, 0.885, 1.000, 0.962),
    (9, "Monologos", 3, "", 0.692, 0.909, 0.885, 1.000, 0.962),
    (11, "Toulmin", 1, "", 0.661, 0.946, 0.858, 1.000, 0.912),
    (12, "FBK-NLP", 3, "", 0.645, 0.771, 0.875, 1.000, 0.980),
    (13, "FallacyFighters", 3, "", 0.643, 0.770, 0.881, 1.000, 1.000),
    (14, "Policelab UU", 2, "", 0.609, 0.939, 0.811, 0.990, 0.835),
    (15, "spIRIT", 2, "", 0.600, 0.600, 0.867, 1.000, 1.000),
    (16, "dugongs", 1, "", 0.583, 0.693, 0.858, 1.000, 0.990),
    (17, "FBK-NLP", 1, "", 0.573, 0.761, 0.841, 1.000, 0.951),
    (18, "ArgGrounded", 1, "", 0.524, 0.864, 0.840, 1.000, 0.996),
    (19, "Synth", 1, "", 0.513, 0.740, 0.809, 1.000, 0.915),
    (20, "FBK-NLP", 2, "", 0.504, 0.687, 0.825, 1.000, 0.971),
    (None, "Trust Issues", 1, "ddagger", 0.396, 0.782, 0.782, 1.000, 0.949),
    (21, "Mohamedbasem", 1, "", 0.371, 0.807, 0.750, 0.976, 0.903),
    (22, "Mohamedbasem", 2, "", 0.358, 0.807, 0.752, 0.991, 0.908),
    (23, "Mohamedbasem", 3, "", 0.357, 0.805, 0.743, 0.976, 0.896),
    (24, "Monologos", 1, "", 0.355, 0.816, 0.680, 1.000, 0.685),
    (25, "ArgSib", 1, "", 0.326, 0.668, 0.774, 1.000, 0.996),
    (26, "UTV_AP", 1, "star", 0.307, 0.479, 0.757, 1.000, 0.964),
    (26, "UTV_AP", 2, "", 0.307, 0.479, 0.757, 1.000, 0.964),
    (None, "FallacyFighters", 1, "ddagger", 0.303, 0.307, 0.768, 1.000, 1.000),
    (28, "Argmining_GIU", 1, "", 0.287, 0.738, 0.537, 0.896, 0.429),
    (28, "Argmining_GIU", 2, "", 0.287, 0.738, 0.666, 1.000, 0.710),
    (28, "Argmining_GIU", 3, "", 0.287, 0.738, 0.537, 0.896, 0.429),
    (31, "Kabir Raj Singh", 3, "", 0.183, 0.746, 0.524, 0.848, 0.540),
    (32, "TTLAB", 1, "", 0.057, 0.708, 0.570, 0.998, 0.655),
    (33, "dind-uoa", 2, "", 0.039, 0.309, 0.538, 0.997, 0.577),
    (34, "dind-uoa", 1, "", 0.038, 0.309, 0.527, 0.998, 0.546),
    (35, "spIRIT", 3, "", 0.029, 0.451, 0.337, 0.755, 0.228),
    (36, "KG", 2, "", 0.003, 0.302, 0.414, 0.939, 0.300),
    (37, "KG", 3, "", 0.003, 0.264, 0.408, 0.962, 0.260),
    (None, "Trust Issues", 2, "ddagger", 0.003, 0.203, 0.482, 0.996, 0.446),
    (38, "KG", 1, "", 0.002, 0.254, 0.429, 0.964, 0.322),
    (39, "WeLLM", 2, "", 0.002, 0.192, 0.432, 1.000, 0.293),
    (None, "Trust Issues", 3, "ddagger", 0.002, 0.178, 0.481, 0.996, 0.444),
    (40, "MaheerH", 1, "", 0.000, 0.209, 0.001, 0.000, 0.002),
    (None, "MaheerH", 2, "ddagger", 0.000, 0.161, 0.010, 0.025, 0.004),
    (41, "WeLLM", 1, "", 0.000, 0.098, 0.301, 0.841, 0.061),
    (42, "MaheerH", 3, "", 0.000, 0.044, 0.381, 0.952, 0.190),
    (43, "ArgGrounded", 2, "", 0.000, 0.017, 0.547, 1.000, 0.640),
    (44, "ArgGrounded", 3, "", 0.000, 0.003, 0.549, 1.000, 0.647),
    (45, "Toulmin", 2, "", 0.000, 0.000, 0.275, 0.729, 0.096),
]


# ---------------------------------------------------------------------------
# Figure 2: Official PART 2027 Leaderboard Position & Shift Progression
# ---------------------------------------------------------------------------
def make_fig2_leaderboard() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.35, 2.22), gridspec_kw={"width_ratios": [1.18, 1.0]})

    # Panel A: Task 2 Set 3 Strict Accuracy vs Mean F1 (all 59 runs)
    ranked_other = [r for r in T2_LEADERBOARD if r[0] is not None and r[1] != "Archeology"]
    non_comp = [r for r in T2_LEADERBOARD if r[0] is None]
    arch = [r for r in T2_LEADERBOARD if r[1] == "Archeology"][0]

    ax1.scatter(
        [r[4] for r in non_comp], [r[5] for r in non_comp],
        c="#C5CCD3", marker="x", s=26, linewidths=1.0, zorder=2,
        label="Non-compliant runs (14)",
    )
    ax1.scatter(
        [r[4] for r in ranked_other], [r[5] for r in ranked_other],
        c=BLUE, alpha=0.72, s=24, edgecolors="white", linewidths=0.4, zorder=3,
        label="Compliant ranked runs (44)",
    )
    ax1.scatter(
        [arch[4]], [arch[5]],
        c=ORANGE, marker="*", s=140, edgecolors=NAVY, linewidths=0.7, zorder=5,
        label="Archeology (Run 1: #5 strict, #3 F1)",
    )

    # Median reference line
    ranked_all = [r for r in T2_LEADERBOARD if r[0] is not None]
    med_strict = float(np.median([r[4] for r in ranked_all]))
    ax1.axvline(med_strict, color="#7A869A", ls="--", lw=0.85, zorder=1)
    ax1.text(med_strict - 0.02, 0.94, f"Ranked median\n({med_strict:.3f})",
             fontsize=6.5, color="#556070", ha="right", va="top")

    ax1.annotate(
        "Archeology\n(0.828, 0.960)",
        xy=(arch[4], arch[5]), xytext=(0.43, 0.94),
        fontsize=6.9, fontweight="bold", color="#9A3E00",
        arrowprops=dict(arrowstyle="->", color=ORANGE, lw=0.9),
        ha="left", va="center",
    )
    top1 = [r for r in T2_LEADERBOARD if r[0] == 1][0]
    ax1.annotate(
        "#1 spIRIT\n(0.978, 0.995)",
        xy=(top1[4], top1[5]), xytext=(0.74, 0.65),
        fontsize=6.5, color=NAVY,
        arrowprops=dict(arrowstyle="->", color=NAVY, lw=0.7),
        ha="center", va="top",
    )

    ax1.set_xlim(-0.04, 1.05)
    ax1.set_ylim(-0.04, 1.06)
    ax1.set_xlabel("Set 3 Strict Accuracy (Primary)")
    ax1.set_ylabel("Set 3 Mean Item F1")
    ax1.set_title("(a) Task 2 Leaderboard (59 runs, 27 teams)")
    ax1.grid(True, linestyle=":", alpha=0.45, lw=0.6)
    ax1.legend(loc="lower right", frameon=True, framealpha=0.95, edgecolor="#D0D7DE", fontsize=6.4)

    # Panel B: Set 1 -> Set 2 -> Set 3 degradation curves (Task 1 & Task 2)
    xs = np.array([0, 1, 2])
    labels = ["Set 1\n(in-dist.)", "Set 2\n(4.4x scale)", "Set 3\n(extreme shift)"]

    arch_t1 = [1.000, 0.983, 0.874]
    arch_t2 = [1.000, 0.961, 0.828]
    med_t1 = [
        float(np.median([r[7] for r in T1_LEADERBOARD if r[0] is not None])),
        float(np.median([r[8] for r in T1_LEADERBOARD if r[0] is not None])),
        float(np.median([r[4] for r in T1_LEADERBOARD if r[0] is not None])),
    ]
    med_t2 = [
        float(np.median([r[7] for r in T2_LEADERBOARD if r[0] is not None])),
        float(np.median([r[8] for r in T2_LEADERBOARD if r[0] is not None])),
        float(np.median([r[4] for r in T2_LEADERBOARD if r[0] is not None])),
    ]
    q25_t2 = [
        float(np.percentile([r[7] for r in ranked_all], 25)),
        float(np.percentile([r[8] for r in ranked_all], 25)),
        float(np.percentile([r[4] for r in ranked_all], 25)),
    ]
    q75_t2 = [
        float(np.percentile([r[7] for r in ranked_all], 75)),
        float(np.percentile([r[8] for r in ranked_all], 75)),
        float(np.percentile([r[4] for r in ranked_all], 75)),
    ]

    ax2.fill_between(xs, q25_t2, q75_t2, color=BLUE, alpha=0.12, label="Ranked T2 IQR (25-75%)")
    ax2.plot(xs, arch_t1, "-o", color=TEAL, lw=1.6, ms=4.8, label="Archeology T1 (macro-F1)")
    ax2.plot(xs, arch_t2, "-s", color=ORANGE, lw=1.8, ms=5.0, label="Archeology T2 (strict)")
    ax2.plot(xs, med_t1, "--^", color=TEAL, alpha=0.65, lw=1.1, ms=3.8, label="Ranked median T1")
    ax2.plot(xs, med_t2, "--v", color=BLUE, alpha=0.80, lw=1.1, ms=3.8, label="Ranked median T2")

    # Clean non-overlapping value labels
    ax2.text(2.05, arch_t1[2] + 0.015, "0.874", fontsize=6.7, color="#00664B", fontweight="bold", va="center")
    ax2.text(2.05, arch_t2[2] - 0.012, "0.828", fontsize=6.7, color="#9A3E00", fontweight="bold", va="center")
    ax2.text(2.05, med_t1[2], f"{med_t1[2]:.3f}", fontsize=6.4, color=TEAL, va="center")
    ax2.text(2.05, med_t2[2], f"{med_t2[2]:.3f}", fontsize=6.4, color=BLUE, va="center")
    ax2.text(1.0, arch_t1[1] + 0.045, "0.983", fontsize=6.2, color="#00664B", ha="center", va="bottom")
    ax2.text(0.84, arch_t2[1] - 0.105, "0.961", fontsize=6.2, color="#9A3E00", ha="right", va="top")

    ax2.set_xticks(xs)
    ax2.set_xticklabels(labels)
    ax2.set_xlim(-0.18, 2.42)
    ax2.set_ylim(0.0, 1.12)
    ax2.set_ylabel("Primary Metric")
    ax2.set_title("(b) Robustness Across Test Shifts")
    ax2.grid(True, linestyle=":", alpha=0.45, lw=0.6)
    ax2.legend(loc="lower left", frameon=True, framealpha=0.92, edgecolor="#D0D7DE", fontsize=6.3)

    fig.tight_layout(w_pad=1.6)
    save(fig, "fig2_leaderboard")


# ---------------------------------------------------------------------------
# Figure 3: Pre-test dual-suite stress analysis + Post-submission ablation
# ---------------------------------------------------------------------------
def parse_comparison_llm() -> dict[str, tuple[float, float]]:
    """Parse Mode: llm Stress T2 vs Synth T2 from runs/Eval_notebook4/.../comparison.md."""
    comp = REPO_DIR / "runs" / "Eval_notebook4" / "runs" / "full_eval" / "Qwen3.5-4B" / "comparison.md"
    txt = comp.read_text(encoding="utf-8")
    sec = txt.split("## Mode: llm")[1].split("### Paired, llm:")[0]
    out: dict[str, tuple[float, float]] = {}
    for ln in sec.splitlines():
        if ln.startswith("| ") and not ln.startswith("| axis") and not ln.startswith("|---"):
            parts = [p.strip() for p in ln.strip("|").split("|")]
            ax = parts[0]
            st2 = float(parts[3].split()[0])
            sy2 = float(parts[4].split()[0])
            out[ax] = (st2, sy2)
    return out


def make_fig3_robustness() -> None:
    dual = parse_comparison_llm()
    ab_path = REPO_DIR.parent / "ablation_eval" / "runs" / "ablation" / "Qwen3.5-4B" / "summary.json"
    ab = json.loads(ab_path.read_text(encoding="utf-8"))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.35, 2.38), gridspec_kw={"width_ratios": [1.35, 1.0]})

    # Panel A: Selected representative pre-test axes (grouped from robust -> suite-disagree -> structural limits)
    axes_order = [
        ("huge", "huge (533-987 w.)"),
        ("vocabulary", "vocabulary"),
        ("noise", "noise"),
        ("negation", "negation"),
        ("reported", "reported"),
        ("hardnames", "hardnames*"),
        ("decoys", "decoys*"),
        ("content", "content*"),
        ("combo", "combo"),
        ("multitarget", "multitarget"),
        ("nonce", "nonce verbs"),
        ("coref", "coref / multi."),
    ]
    y = np.arange(len(axes_order))
    st_vals = [dual[k][0] for k, _ in axes_order]
    sy_vals = [dual[k][1] for k, _ in axes_order]
    h = 0.36

    ax1.barh(y - h / 2, st_vals, height=h, color=BLUE, label="Stress suite (text edits)")
    ax1.barh(y + h / 2, sy_vals, height=h, color=ORANGE, alpha=0.88, label="Synthetic suite (graph-first)")
    ax1.axvline(0.95, color="#556070", ls="--", lw=0.75)
    ax1.text(0.93, 8.6, "0.95", fontsize=6.2, color="#556070", ha="right")
    ax1.text(0.02, 11.0, "0.00 / 0.00", fontsize=6.2, color="#556070", va="center")

    ax1.set_yticks(y)
    ax1.set_yticklabels([lbl for _, lbl in axes_order], fontsize=7.2)
    ax1.invert_yaxis()
    ax1.set_xlim(0.0, 1.08)
    ax1.set_xlabel("Task 2 Strict Accuracy (Pre-Test Qwen3.5-4B)")
    ax1.set_title("(a) Pre-Test Dual-Suite Diagnostics (*suites disagree)")
    ax1.grid(True, axis="x", linestyle=":", alpha=0.45, lw=0.6)
    ax1.legend(loc="lower right", frameon=True, framealpha=0.95, edgecolor="#D0D7DE", fontsize=6.3)

    # Panel B: Post-submission ablation on the 3 differentiating axes + 6-axis non-multiphrase avg
    cats = ["multiphrase", "nonce_all", "hard_names\n_scale", "6-axis avg\n(excl. multi.)"]
    strats = [
        ("baseline_2field", "2-field (917843e)", NAVY),
        ("few_shot", "4-field few-shot", BLUE),
        ("few_shot_rules", "4-field FS+rules", TEAL),
        ("rewriter", "LLM rewriter", ORANGE),
    ]
    x = np.arange(len(cats))
    w = 0.19
    for idx, (st_key, st_lbl, col) in enumerate(strats):
        res = ab["results"][st_key]
        non_mp = [res[k]["task2"]["strict_accuracy"] for k in res if k != "multiphrase"]
        vals = [
            res["multiphrase"]["task2"]["strict_accuracy"],
            res["nonce_all"]["task2"]["strict_accuracy"],
            res["hard_names_scale"]["task2"]["strict_accuracy"],
            float(np.mean(non_mp)),
        ]
        bars = ax2.bar(x + (idx - 1.5) * w, vals, width=w, color=col, label=st_lbl)
        for b, v in zip(bars, vals):
            if v <= 0.60:
                ax2.text(b.get_x() + b.get_width() / 2 + 0.05, v + 0.015, f"{v:.2f}",
                         ha="center", va="bottom", fontsize=5.6, color=col, fontweight="bold")
            elif st_key == "rewriter" and v >= 0.999:
                ax2.text(b.get_x() + b.get_width() / 2, v + 0.012, "1.00",
                         ha="center", va="bottom", fontsize=5.6, color=col, fontweight="bold")

    ax2.set_xticks(x)
    ax2.set_xticklabels(cats, fontsize=6.8)
    ax2.set_ylim(0.48, 1.22)
    ax2.set_yticks([0.5, 0.6, 0.7, 0.8, 0.9, 1.0])
    ax2.set_ylabel("Task 2 Strict Accuracy")
    ax2.set_title("(b) Post-Submission Dev Ablation (350 puzzles)")
    ax2.grid(True, axis="y", linestyle=":", alpha=0.45, lw=0.6)
    ax2.legend(loc="upper center", ncol=2, frameon=True, framealpha=0.95, edgecolor="#D0D7DE",
               fontsize=6.0, columnspacing=0.8, handlelength=1.2)

    fig.tight_layout(w_pad=1.5)
    save(fig, "fig3_robustness")


if __name__ == "__main__":
    make_fig1_architecture()
    make_fig2_leaderboard()
    make_fig3_robustness()
    print("All figures generated successfully.")
