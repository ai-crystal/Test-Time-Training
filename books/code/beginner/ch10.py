# -*- coding: utf-8 -*-
"""第 10 章插图。"""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "common"))
import matplotlib.pyplot as plt

import diagram as dg

OUT = dg.root() / "books" / "beginner" / "images" / "ch10"
NL = "\n"


def fig01() -> None:
    fig = plt.figure(figsize=(13.0 / 2.54, 7.2 / 2.54), dpi=300)
    ax = fig.add_axes([0.165, 0.15, 0.80, 0.78])

    t = np.linspace(0, 1, 300)
    stable = 0.62 + 0.16 * (1 - np.exp(-3.2 * t))
    crash = 0.62 + 0.13 * (1 - np.exp(-2.6 * t)) - 0.30 / (1 + np.exp(-11 * (t - 0.62)))

    ax.plot(t, stable, color=dg.BLUE, lw=1.6)
    ax.plot(t, crash, color=dg.RED, lw=1.6)
    ax.axhline(0.62, color=dg.GREY, lw=0.9, ls=(0, (3, 2.5)))

    ax.text(0.98, stable[-1] + 0.02, "有约束", fontsize=8.4, color=dg.BLUE,
            ha="right", va="bottom")
    ax.text(0.98, crash[-1] - 0.02, "无约束", fontsize=8.4, color=dg.RED,
            ha="right", va="top")
    ax.text(0.02, 0.585, "不做适应时的水平", fontsize=8.0, color=dg.GREY,
            ha="left", va="top")

    ax.text(0.34, 0.44, "误差开始累积", fontsize=8.0, color=dg.RED, ha="left")

    ax.set_xlim(0, 1)
    ax.set_ylim(0.3, 0.92)
    ax.set_xticks([])
    ax.set_yticks([0.4, 0.6, 0.8])
    ax.set_yticklabels(["40%", "60%", "80%"], fontsize=8.2)
    ax.set_xlabel("流进来的样本数", fontsize=8.6, labelpad=4)
    ax.set_ylabel("滑动窗口准确率", fontsize=8.6, labelpad=4)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(dg.LINE)
    ax.tick_params(colors=dg.GREY, length=3)
    ax.grid(axis="y", color="#EDF0F4", lw=0.8)
    ax.set_axisbelow(True)
    ax.text(0.02, 0.33, "示意", fontsize=8.2, color=dg.GREY, style="italic")

    dg.save(fig, OUT / "fig01.png")


if __name__ == "__main__":
    fig01()
