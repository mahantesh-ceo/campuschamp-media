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


def disintegrant():
    plt.scatter([2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5, 6, 6.5], [11.8, 11.0, 10.4, 9.1, 8.8, 7.4, 6.9, 5.6, 5.3, 4.0])
    plt.xlabel("Disintegrant (%)")
    plt.ylabel("Disintegration time (min)")


def shifts():
    plt.boxplot([[86, 95, 90, 97, 83, 93, 88, 96], [89, 90, 88, 91, 89, 90, 88, 90], [84, 90, 80, 87, 92, 82, 88, 85]],
                tick_labels=["Day", "Evening", "Night"])
    plt.ylabel("Dissolved at 30 min (%)")


def dissolution():
    plt.plot([0, 10, 20, 30, 45], [0, 38, 64, 81, 92], marker="o")
    plt.title("Dissolution, batch B-12")
    plt.xlabel("Time (min)")
    plt.ylabel("Drug dissolved")


def impurity():
    x = [0, 3, 6, 9, 12]
    plt.plot(x, [0.1, 0.2, 0.5, 1.1, 2.0], marker="o")
    plt.plot(x, [0.1, 0.12, 0.15, 0.2, 0.25], marker="s")
    plt.xticks(x)
    plt.xlabel("Month")
    plt.ylabel("Impurity (%)")


def same_assay():
    x, y = [0, 3, 6, 9, 12], [100.1, 99.6, 99.0, 98.7, 98.1]
    fig = plt.gcf()
    fig.set_size_inches(4, 4.6)
    for ax, name, low, high in zip(fig.subplots(2, 1), ["Chart 1", "Chart 2"], [98, 0], [100.5, 110]):
        ax.plot(x, y, marker="o")
        ax.set_title(name)
        ax.set_ylim(low, high)
        ax.set_xticks(x)
        ax.set_ylabel("Assay (%)")
    ax.set_xlabel("Month")
    plt.tight_layout()


def one_dose():
    x = [0, 1, 2, 4, 6, 8, 12]
    plt.plot(x, [0.0, 4.1, 5.6, 4.4, 3.0, 2.0, 0.9], marker="o")
    plt.xticks(range(0, 13, 2))
    plt.xlabel("Time after dose (h)")
    plt.ylabel("Concentration (µg/mL)")


def window():
    plt.plot([0, 0.5, 1, 2, 3, 4, 6, 8], [0.0, 6.0, 11.5, 9.0, 7.0, 5.5, 3.4, 2.1], marker="o")
    plt.axhspan(3, 8, color="green", alpha=0.15)
    plt.text(8.2, 8, "MTC", ha="right", va="bottom")
    plt.text(2, 2.9, "MEC", va="top")
    plt.ylim(0, 13)
    plt.xlabel("Time after dose (h)")
    plt.ylabel("Concentration (µg/mL)")


def log_fall():
    x = [2, 5, 8, 11]
    plt.plot(x, [8, 4, 2, 1], marker="o")
    plt.yscale("log")
    plt.minorticks_off()
    plt.yticks([1, 2, 4, 8], ["1", "2", "4", "8"])
    plt.xticks(x)
    plt.grid(True, alpha=0.4)
    plt.xlabel("Time after dose (h)")
    plt.ylabel("Concentration (µg/mL)")


def cut_axis():
    plt.bar(["Ward A", "Ward B"], [42, 48], width=0.5)
    plt.ylim(40, 50)
    plt.yticks(range(40, 51, 2))
    plt.ylabel("Number of reports")


def serious_part():
    drugs = ["Drug A", "Drug B", "Drug C"]
    plt.bar(drugs, [90, 30, 60], width=0.6, label="Non-serious")
    plt.bar(drugs, [10, 20, 20], width=0.6, bottom=[90, 30, 60], label="Serious", color="red")
    plt.yticks(range(0, 101, 10))
    plt.grid(True, axis="y", alpha=0.4)
    plt.ylabel("Number of reports")
    plt.legend()


def fast_slow():
    x = [0, 15, 30, 45, 60]
    plt.plot(x, [0, 80, 93, 97, 98], marker="o", label="Tablet A")
    plt.plot(x, [0, 35, 62, 80, 96], marker="s", label="Tablet B")
    plt.xticks(x)
    plt.yticks(range(0, 101, 20))
    plt.grid(True, alpha=0.4)
    plt.xlabel("Time (min)")
    plt.ylabel("Drug released (%)")
    plt.legend(loc="lower right")


def stage_s1():
    tablets = ["V1", "V2", "V3", "V4", "V5", "V6"]
    bars = plt.bar(tablets, [91, 88, 82, 95, 90, 94])
    plt.bar_label(bars, label_type="center", color="white", fontsize=12)
    plt.axhline(85, color="black", linestyle="--", label="Q + 5 = 85")
    plt.axhline(80, color="red", label="Q = 80")
    plt.ylim(0, 125)
    plt.yticks(range(0, 101, 20))
    plt.ylabel("Released at 30 min (%)")
    plt.legend(loc="upper center", ncol=2)


def too_fast():
    x = [0, 1, 2, 4, 6, 8, 12]
    plt.plot(x, [0, 55, 62, 70, 80, 88, 97], marker="o")
    for hour, low, high in ((1, 20, 40), (4, 50, 75), (12, 80, 100)):
        plt.vlines(hour, low, high, color="green", linewidth=10, alpha=0.3)
    plt.xticks([0, 1, 4, 8, 12])
    plt.yticks(range(0, 101, 20))
    plt.xlabel("Time (h)")
    plt.ylabel("Drug released (%)")


def small_fall():
    x = [0, 3, 6, 9, 12]
    plt.plot(x, [99.0, 98.8, 98.5, 98.3, 98.0], marker="o")
    plt.xticks(x)
    plt.yticks([98.0, 98.5, 99.0])
    plt.grid(True, alpha=0.4)
    plt.xlabel("Month")
    plt.ylabel("Assay (%)")


def wards():
    plt.scatter([3, 4, 5, 6, 7, 8, 9, 10], [2, 4, 3, 6, 7, 7, 10, 11])
    plt.xticks(range(2, 12, 2))
    plt.yticks(range(0, 13, 2))
    plt.xlabel("Medicines per patient")
    plt.ylabel("Falls in a month")


def two_studies():
    axes = plt.gcf().subplots(1, 2, sharey=True)
    for ax, name, sd in zip(axes, ("Study 1", "Study 2"), (0.4, 3)):
        ax.bar(["A", "B"], [4, 6], yerr=[sd, sd], capsize=8)
        ax.set_title(name)
        ax.set_xlabel("Drug")
        ax.set_ylim(0, 10)
    axes[0].set_ylabel("Fall in pain score")


CHARTS = {"5-1": {"check-style": drying, "check-limits": fridge},
          "5-2": {"check-relation": disintegrant, "check-spread": shifts},
          "5-3": {"check-names": dissolution, "check-legend": impurity, "check-axis": same_assay},
          "5-4": {"check-parts": one_dose, "check-window": window, "check-log": log_fall},
          "5-5": {"check-axis": cut_axis, "check-stacked": serious_part},
          "5-6": {"check-first": fast_slow, "check-s1": stage_s1, "check-limits": too_fast},
          "5-7": {"check-axis": small_fall, "check-wards": wards, "check-spread": two_studies}}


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
