# -*- coding: utf-8 -*-
"""精通篇第 3 章插图。"""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "common"))
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse

import diagram as dg

OUT = dg.root() / "books" / "mastery" / "images" / "ch03"
NL = "\n"


def fig01() -> None:
    fig, ax = dg.canvas(13.0, 7.6)

    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")

    cx, cy, rx, ry = 38, 46, 22, 24
    ax.add_patch(Ellipse((cx, cy), 2 * rx, 2 * ry, facecolor="#F7F9FC",
                         edgecolor="#C3CDDA", lw=0.9, ls=(0, (4, 3)), zorder=1))
    ax.add_patch(Ellipse((cx, cy), rx, ry, facecolor="none",
                         edgecolor="#E3E9F0", lw=0.8, zorder=1))

    ax.scatter([cx], [cy], s=26, color=dg.INK, zorder=4)
    dg.text(ax, cx - 12, cy + 9, "源域特征中心", size=8.0, color=dg.GREY)

    v = np.array([24.0, -17.0])
    full = np.array([cx, cy]) + v
    # 与椭圆的交点
    t = 1.0 / np.sqrt((v[0] / rx) ** 2 + (v[1] / ry) ** 2)
    part = np.array([cx, cy]) + v * t

    ax.annotate("", xy=tuple(full), xytext=(cx, cy),
                arrowprops=dict(arrowstyle="-|>", color=dg.RED, lw=1.3))
    dg.text(ax, full[0] + 2, full[1] - 4, "无约束的更新", size=8.2, color=dg.RED,
            ha="left")

    ax.annotate("", xy=tuple(part), xytext=(cx, cy),
                arrowprops=dict(arrowstyle="-|>", color=dg.BLUE, lw=1.3))
    dg.text(ax, part[0] - 6, part[1] - 11, "截断到约束内", size=8.2,
            color=dg.BLUE, ha="center")

    ax.plot([full[0], part[0]], [full[1], part[1]], color=dg.GREY, lw=0.8,
            ls=(0, (2, 2)))

    dg.text(ax, 8, 12, "对齐项的等距线", size=8.0, color=dg.GREY, ha="left")
    dg.text(ax, 72, 84, NL.join(["约束越大，", "能走的路径越短"]), size=8.4,
            color=dg.INK, ha="left")
    dg.text(ax, 72, 62, NL.join(["约束为零时，", "更新可能走到很远"]), size=8.4,
            color=dg.GREY, ha="left")

    dg.save(fig, OUT / "fig01.png")


if __name__ == "__main__":
    fig01()
