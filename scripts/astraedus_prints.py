"""Homepage prints for the Astraedus spread (public/images/projects/astraedus/print-*.webp).

    gh search prs --author astraedus --merged --limit 1000 --json closedAt \
        --jq '.[].closedAt[:10]' > /tmp/prs.txt
    python3 scripts/astraedus_prints.py /tmp/prs.txt

Numbers drawn on the harness print come from the astraedus/system and astraedus/ops repos (7 Dec 2026):
HOOKS.md "53 hook entries across 11 events", crontab-backup.txt (40 jobs), claude/skills (35), claude/agents (9).
Re-check them before regenerating.
"""
import sys
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyBboxPatch
from PIL import Image

OUT = Path(__file__).resolve().parent.parent / "public/images/projects/astraedus"
BG, INK, DIM, RULE, GOLD = "#0d0d1f", "#f2f0ff", "#8c8a9e", "#3a3850", "#f2c27b"
SANS, MONO = "IBM Plex Sans", "IBM Plex Mono"
for f in font_manager.findSystemFonts():
    if "IBMPlex" in f:
        font_manager.fontManager.addfont(f)


def save(fig, name, size):
    png = OUT / f"{name}.png"
    fig.savefig(png, dpi=200, facecolor=BG)
    plt.close(fig)
    Image.open(png).convert("RGB").resize(size, Image.LANCZOS).save(OUT / f"{name}.webp", quality=82)
    png.unlink()


def harness():
    # 640x400: the Claude Code session in the middle, what the harness adds around it.
    fig = plt.figure(figsize=(6.4, 4.0))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 64); ax.set_ylim(0, 40); ax.axis("off")
    fig.patch.set_facecolor(BG)
    cx, cy = 32, 19
    nodes = [
        (11, 32, "53 hooks", "guards + boot digest"),
        (53, 32, "40 cron jobs", "reviews, audits, publish"),
        (10.5, 19, "memory", "state, lessons, decisions"),
        (53.5, 19, "inboxes", "Telegram · Discord · mail"),
        (11, 6, "own GitHub", "258 merged PRs"),
        (53, 6, "35 skills · 9 agents", "procedures + subagents"),
    ]
    for x, y, head, sub in nodes:
        ax.plot([cx, x], [cy, y], color=RULE, lw=1.2, zorder=1)
    for x, y, head, sub in nodes:
        ax.add_patch(FancyBboxPatch((x - 9.2, y - 3.6), 18.4, 7.2, boxstyle="round,pad=0,rounding_size=0.6",
                                    fc=BG, ec=RULE, lw=1.2, zorder=2))
        ax.text(x, y + 1.0, head, ha="center", va="center", color=INK, fontsize=11.5, family=SANS,
                weight="semibold", zorder=3)
        ax.text(x, y - 1.8, sub, ha="center", va="center", color=DIM, fontsize=7.4, family=MONO, zorder=3)
    ax.add_patch(FancyBboxPatch((cx - 9, cy - 4.4), 18, 8.8, boxstyle="round,pad=0,rounding_size=0.8",
                                fc="#1a1830", ec=GOLD, lw=1.6, zorder=2))
    ax.text(cx, cy + 1.3, "Claude Code", ha="center", va="center", color=GOLD, fontsize=13, family=SANS,
            weight="bold", zorder=3)
    ax.text(cx, cy - 2.0, "the model and its tools", ha="center", va="center", color=DIM, fontsize=7.6,
            family=MONO, zorder=3)
    save(fig, "print-harness", (640, 400))


def prs(path):
    # 560x350: merged pull requests per month by the astraedus account.
    months = Counter(l.strip()[:7] for l in Path(path).read_text().split() if l.strip()[:2] == "20")
    keys = [f"2026-{m:02d}" for m in range(3, 13)]
    vals = [months.get(k, 0) for k in keys]
    labels = ["Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    fig, ax = plt.subplots(figsize=(5.6, 3.5))
    fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
    ax.bar(range(len(vals)), vals, color=GOLD, width=0.62)
    for i, v in enumerate(vals):
        ax.text(i, v + 1.5, str(v), ha="center", va="bottom", color=INK, fontsize=8.5, family=MONO)
    ax.set_xticks(range(len(vals)), labels, color=DIM, fontsize=8.5, family=MONO)
    ax.set_yticks([])
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(RULE)
    ax.tick_params(axis="x", length=0, pad=6)
    ax.set_ylim(0, max(vals) * 1.22)
    ax.set_title(f"pull requests merged per month · {sum(vals)} from Mar to 7 Dec 2026", color=DIM, fontsize=8.5,
                 family=MONO, loc="left", pad=10)
    fig.subplots_adjust(left=0.04, right=0.97, top=0.86, bottom=0.12)
    save(fig, "print-prs", (560, 350))


def emblem():
    # 440x550: the ouroboros thumbnail, scaled so the 500 px height fills 550, centre-cropped.
    im = Image.open(OUT.parent / "astraedus.webp").convert("RGB")
    im = im.resize((880, 550), Image.LANCZOS).crop((220, 0, 660, 550))
    im.save(OUT / "print-emblem.webp", quality=82)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    harness(); emblem(); prs(sys.argv[1])
