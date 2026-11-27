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




def fig02() -> None:
    """滑动窗口评估的时间轴。"""
    fig, ax = dg.canvas(13.0, 8.2)

    def to_y(acc):
        return 56 + (acc - 55) / 30 * 32

    xs = np.linspace(12, 94, 300)
    acc = 62 + 14 * (1 - np.exp(-(xs - 12) / 38)) - 6 / (1 + np.exp(-(xs - 62) / 3))
    ys = to_y(acc)

    dg.text(ax, 12, 94, "窗口准确率", size=8.2, color=dg.GREY, ha="left")
    dg.text(ax, 92, 94, "示意", size=8.0, color=dg.GREY, style="italic", ha="right")

    for a, lab in ((60, "60%"), (70, "70%"), (80, "80%")):
        dg.line(ax, (12, to_y(a)), (94, to_y(a)), color="#EDF0F4", lw=0.8)
        dg.text(ax, 11, to_y(a), lab, size=7.6, color=dg.GREY, ha="right")

    ax.plot(xs, ys, color=dg.BLUE, lw=1.6, zorder=4)

    # 样本流轴
    dg.arrow(ax, (12, 46), (96, 46), color=dg.LINE, lw=1.0, mut=8)
    for x in np.arange(12, 94.1, 3.2):
        color = dg.BLUE if x < 62 else dg.ORANGE
        dg.line(ax, (x, 42.5), (x, 46), color=color, lw=1.6)
    dg.text(ax, 34, 50.5, "段一", size=8.0, color=dg.BLUE)
    dg.text(ax, 80, 50.5, "段二，分布已切换", size=8.0, color=dg.ORANGE)
    dg.text(ax, 96, 39.5, "时间", size=7.8, color=dg.GREY, ha="right")

    # 三个窗口位置，越靠右越新
    wins = ((18, 38, False), (28, 48, False), (38, 58, True))
    for x0, x1, cur in wins:
        dg.box(ax, (x0 + x1) / 2, 34, x1 - x0, 9,
               "最近 W 条" if cur else "",
               fc=dg.BLUE_BG if cur else "white",
               ec=dg.BLUE if cur else dg.LINE,
               tc=dg.BLUE, size=7.8,
               ls="-" if cur else (0, (3, 2.5)))
        dg.line(ax, (x1, 38.8), (x1, to_y(np.interp(x1, xs, acc)) - 1.2),
                color=dg.BLUE if cur else dg.LINE, lw=0.9, ls=(0, (2, 2)))
        ax.plot([x1], [to_y(np.interp(x1, xs, acc))], "o", ms=3.2,
                color=dg.BLUE, zorder=6)

    dg.arrow(ax, (40, 17), (62, 17), color=dg.GREY, lw=1.0, rad=-0.16)
    dg.text(ax, 51, 21, "随时间向右滑动", size=7.8, color=dg.GREY)

    dg.text(ax, 68, 36, "虚线框是早先的窗口位置", size=8.2, color=dg.GREY, ha="left")
    dg.text(ax, 68, 29.5, "读数等于窗口内命中数除以 W", size=8.2, color=dg.INK, ha="left")
    dg.text(ax, 68, 23, "右端贴着当下，只反映近期表现", size=8.2, color=dg.GREY, ha="left")

    dg.save(fig, OUT / "fig02.png")


if __name__ == "__main__":
    fig01()
    fig02()
