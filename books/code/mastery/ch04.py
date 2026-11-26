# -*- coding: utf-8 -*-
"""精通篇第 4 章插图。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "common"))
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

import diagram as dg

OUT = dg.root() / "books" / "mastery" / "images" / "ch04"
NL = "\n"


def ring(ax, x, y, w, h, fc, ec):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                boxstyle="round,pad=0,rounding_size=1.6",
                                facecolor=fc, edgecolor=ec, lw=0.9, zorder=2))


def fig01() -> None:
    fig, ax = dg.canvas(13.0, 7.8)

    ring(ax, 34, 50, 58, 76, "#F8FAFC", "#D5DDE6")
    ring(ax, 34, 50, 45, 60, "#EFF4FA", "#C3D0E0")
    ring(ax, 34, 50, 32, 44, "#E4EDF8", "#AFC2DA")
    ring(ax, 34, 50, 19, 27, dg.BLUE_BG, dg.BLUE)

    dg.text(ax, 34, 52, NL.join(["深层特征", "语义"]), size=8.6, color=dg.BLUE,
            bold=True)
    dg.text(ax, 34, 76, "中间层", size=7.8, color=dg.GREY)
    dg.text(ax, 34, 84, "浅层特征", size=7.8, color=dg.GREY)
    dg.text(ax, 34, 96, "输入", size=8.4, color=dg.INK, bold=True)

    dg.arrow(ax, (70, 70), (53, 70), color=dg.GREEN, lw=1.0, rad=-0.15)
    dg.text(ax, 71, 70, NL.join(["归一化层的", "缩放与偏移可改"]), size=8.0,
            color=dg.GREEN, ha="left")

    dg.arrow(ax, (70, 30), (44, 41), color=dg.RED, lw=1.0, rad=0.22,
             ls=(0, (3, 2.5)))
    dg.text(ax, 71, 28, NL.join(["层与层之间的", "映射改不了"]), size=8.0,
            color=dg.RED, ha="left")

    dg.text(ax, 50, 5, "尺度与偏移的调整作用在每一圈上，语义层的偏移需要改映射本身",
            size=8.2, color=dg.GREY)

    dg.save(fig, OUT / "fig01.png")


if __name__ == "__main__":
    fig01()
