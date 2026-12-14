#!/usr/bin/env python3
"""Presenter only. Turns the lines attendees paste into two figures and a spoken summary.

  python3 room.py pasted.txt          writes lab1.png and lab2.png next to this file, prints the numbers

pasted.txt can be messy: every line containing D|..., A|... or P|... is used, everything else is ignored, and a team
that pastes twice counts once (first line wins). Needs matplotlib.
"""
import re, sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAVY, RED, GREY = "#1B365D", "#990000", "#5F6B7A"
OUT = Path(__file__).resolve().parent
plt.rcParams.update({"font.family": ["Arial", "DejaVu Sans"], "font.size": 15, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.edgecolor": GREY})


def read(path):
    rows = {"D": {}, "A": {}, "P": {}}
    for line in Path(path).read_text(errors="replace").splitlines():
        m = re.search(r"\b([DAP])\|(\d+)\|(.*)", line)
        if m:
            rows[m[1]].setdefault(int(m[2]), m[3].strip().split("|"))
    return rows


def wilson(k, n):
    if not n:
        return 0, 0
    p, z = k / n, 1.96
    c, h = (p + z * z / 2 / n) / (1 + z * z / n), z * (p * (1 - p) / n + z * z / 4 / n / n) ** .5 / (1 + z * z / n)
    return c - h, c + h


def lab1(d):
    rows = []
    for team, r in d.items():
        try:
            rows.append(dict(pi=float(r[1]), i=int(r[2]), pd=float(r[3]), d=int(r[4]), cover=int(r[5]), brier=float(r[7]),
                             trend=float(r[9])))
        except (ValueError, IndexError):
            print(f"  skipped unreadable Lab 1 line from team {team}")
    if not rows:
        return
    n = len(rows)
    hit, total = sum(r["cover"] for r in rows), 4 * n
    print(f"\nLab 1: {n} teams")
    print(f"  90% intervals contained the truth {hit}/{total} = {hit / total:.0%}")
    print(f"  mean Brier score {sum(r['brier'] for r in rows) / n:.3f} (always saying 0.5 scores 0.25)")
    for name, p, f in (("fall at high load", "pi", "i"), ("drift", "pd", "d")):
        yes, no = [r[p] for r in rows if r[f]], [r[p] for r in rows if not r[f]]
        print(f"  {name}: reported (p >= 0.5) by {sum(v >= .5 for v in yes)}/{len(yes)} teams where real, "
              f"{sum(v >= .5 for v in no)}/{len(no)} where absent")
    fig, ax = plt.subplots(1, 2, figsize=(12, 4.6), sharey=True)
    for a, (title, p, f) in zip(ax, (("Throughput falls at high load", "pi", "i"), ("Service slows over the session", "pd", "d"))):
        for x, truth, col in ((0, 0, RED), (1, 1, NAVY)):
            v = sorted(r[p] for r in rows if r[f] == truth)
            off = [((j % 7) - 3) * .05 for j in range(len(v))]
            a.scatter([x + o for o in off], v, s=70, color=col, alpha=.75, edgecolor="white", linewidth=1.2)
        a.axhline(.5, color=GREY, lw=.8, ls=":")
        a.set(title=title, xlim=(-.5, 1.5), ylim=(-.03, 1.03), xticks=[0, 1], xticklabels=["absent", "present"])
        a.set_xlabel("in truth, the effect was")
    ax[0].set_ylabel("probability the team reported")
    fig.tight_layout()
    fig.savefig(OUT / "lab1.png", dpi=200)


def lab2(d):
    arms = {"paper": [0, 0, 0, 0, []], "record": [0, 0, 0, 0, []]}
    for team, r in d.items():
        try:
            a, acc, tp, pos, fp, neg = r[1], float(r[2]), *map(int, r[3:7])
            s = arms[a]
        except (ValueError, IndexError, KeyError):
            print(f"  skipped unreadable Lab 2 line from team {team}")
            continue
        for j, v in enumerate((tp, pos, fp, neg)):
            s[j] += v
        s[4].append(acc)
    if not any(s[4] for s in arms.values()):
        return
    print("\nLab 2")
    fig, ax = plt.subplots(figsize=(10, 4.6))
    for y, (arm, label) in enumerate((("paper", "Paper only"), ("record", "Full record"))):
        tp, pos, fp, neg, acc = arms[arm]
        if not acc:
            continue
        mean = sum(acc) / len(acc)
        lr = f"{(tp / pos) / (fp / neg):.1f}" if fp else "no false accusations"
        print(f"  {label}: {len(acc)} teams, accuracy {mean:.0%}, caught {tp}/{pos} false claims, accused {fp}/{neg} "
              f"true ones, likelihood ratio of an accusation {lr}")
        col = (RED, NAVY)[y]
        seen = {}
        for v in sorted(acc):
            k = seen[v] = seen.get(v, -1) + 1
            ax.scatter(v * 100, -y + .06 * k, s=80, color=col, alpha=.75, edgecolor="white")
        ax.plot([mean * 100] * 2, [-y - .22, -y - .08], color=col, lw=4)
        ax.annotate(f"mean {mean:.0%}", (mean * 100, -y - .26), ha="center", va="top", color="#222")
    ax.set(yticks=[0, -1], yticklabels=["Paper only", "Full record"], ylim=(-1.55, .75), xlim=(0, 103),
           xlabel="share of the ten claims judged correctly (%), one dot per team")
    ax.axvline(50, color=GREY, lw=.8, ls=":")
    fig.tight_layout()
    fig.savefig(OUT / "lab2.png", dpi=200)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    rows = read(sys.argv[1])
    sums = []
    for team, r in rows["P"].items():
        try:
            sums.append(float(r[0]))
        except (ValueError, IndexError):
            print(f"  skipped unreadable Lab 0 line from team {team}")
    if sums:
        print(f"Lab 0: {len(sums)} verified packings, best {max(sums):.6f}, {sum(s >= 2.635 for s in sums)} reach 2.635")
    lab1(rows["D"])
    lab2(rows["A"])


if __name__ == "__main__":
    main()
