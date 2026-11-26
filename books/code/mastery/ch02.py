# -*- coding: utf-8 -*-
"""精通篇第 2 章插图。"""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "common"))
import matplotlib.pyplot as plt

import diagram as dg

OUT = dg.root() / "books" / "mastery" / "images" / "ch02"
NL = "\n"


def fig01() -> None:
    fig = plt.figure(figsize=(13.0 / 2.54, 7.6 / 2.54), dpi=300)
    ax = fig.add_axes([0.11, 0.16, 0.60, 0.74])

    t = np.linspace(-0.1, 1.95, 200)
    curve = 0.18 + 0.55 * t + 0.26 * t ** 2
    tangent = 0.18 + 0.55 * t

    ax.plot(t, curve, color=dg.BLUE, lw=1.6)
    ax.plot(t, tangent, color=dg.RED, lw=1.2, ls=(0, (4, 2.5)))

    x1 = 1.62
    y_true = 0.18 + 0.55 * x1 + 0.26 * x1 ** 2
    y_lin = 0.18 + 0.55 * x1
    ax.scatter([0], [0.18], s=24, color=dg.INK, zorder=4)
    ax.scatter([x1], [y_true], s=24, color=dg.BLUE, zorder=4)
    ax.scatter([x1], [y_lin], s=24, color=dg.RED, zorder=4)

    ax.annotate("", xy=(0, 2.25), xytext=(0, 0.0),
                arrowprops=dict(arrowstyle="-|>", color=dg.LINE, lw=0.8,
                                shrinkA=0, shrinkB=0))
    ax.annotate("", xy=(2.1, 0.0), xytext=(0, 0.0),
                arrowprops=dict(arrowstyle="-|>", color=dg.LINE, lw=0.8,
                                shrinkA=0, shrinkB=0))

    ax.text(0.07, 0.12, "θ", fontsize=9, color=dg.INK, ha="left")
    ax.text(x1 - 0.05, y_true + 0.14, "真实输出", fontsize=8.2, color=dg.BLUE,
            ha="right")
    ax.text(x1 - 0.04, y_lin - 0.13, "一阶近似", fontsize=8.2, color=dg.RED,
            ha="left")
    ax.annotate("", xy=(x1, y_true), xytext=(x1, y_lin),
                arrowprops=dict(arrowstyle="<|-|>", color=dg.GREY, lw=0.9))
    ax.text(x1 - 0.10, (y_true + y_lin) / 2 - 0.02, "二阶项", fontsize=8.2,
            color=dg.GREY, ha="right", va="center")

    ax.set_xlim(0, 2.1)
    ax.set_ylim(0, 2.25)
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(dg.LINE)
    ax.set_xlabel("沿负梯度方向走的距离 η‖g‖", fontsize=8.6, labelpad=5)
    fig.text(0.025, 0.53, "模型输出", fontsize=8.6, color=dg.INK, rotation=90,
             ha="center", va="center")

    notes = [
        ("输出对参数是仿射时", "曲线退化为直线，二阶项为零", dg.GREEN),
        ("曲率较大时", "一步会走过头，需要更小的 η", dg.ORANGE),
        ("雅可比接近奇异时", "改了参数也不改输出", dg.GREY),
    ]
    y = 0.84
    for head, body, color in notes:
        fig.text(0.78, y, head, fontsize=8.2, color=color, fontweight="bold")
        fig.text(0.78, y - 0.06, body, fontsize=7.8, color=dg.INK)
        y -= 0.21

    dg.save(fig, OUT / "fig01.png")


if __name__ == "__main__":
    fig01()
