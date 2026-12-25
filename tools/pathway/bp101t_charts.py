"""Draw the charts that BP101T check questions ask the student to read.

CLI: python3 -I tools/pathway/bp101t_charts.py [5-1 ...]
Writes media/bp101t/<lesson>/charts/<name>.png in Matplotlib's default style, on a small figure so that the
text is readable on a phone, with a tick at every reading the question asks about.
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def drying():
    x = [0, 10, 20, 30]
    plt.plot(x, [8.5, 6.1, 4.3, 3.0], marker="s", linestyle="--")
    plt.xticks(x)
    plt.xlabel("Minutes")
    plt.ylabel("Moisture (%)")


def fridge():
    x = [0, 4, 8, 12, 16, 20]
    plt.plot(x, [4.8, 5.1, 1.2, 4.9, 9.4, 6.0], marker="o")
    plt.axhline(8, color="red", linestyle="--")
    plt.axhline(2, color="red", linestyle="--")
    plt.xticks(x)
    plt.yticks(range(0, 11, 2))
    plt.xlabel("Hour")
    plt.ylabel("Temperature (°C)")


CHARTS = {"5-1": {"check-style": drying, "check-limits": fridge}}


def main(ids):
    for lid in ids or CHARTS:
        for name, draw in CHARTS[lid].items():
            plt.figure(figsize=(4, 3))
            draw()
            path = os.path.join(ROOT, "media", "bp101t", lid, "charts", name + ".png")
            plt.savefig(path, bbox_inches="tight", dpi=200, metadata={"Software": None})
            plt.close()
            print("wrote", os.path.relpath(path, ROOT))


if __name__ == "__main__":
    main(sys.argv[1:])
