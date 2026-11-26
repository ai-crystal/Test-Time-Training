# -*- coding: utf-8 -*-
"""精通篇第 7 章插图。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "common"))
import matplotlib.pyplot as plt

import diagram as dg

OUT = dg.root() / "books" / "mastery" / "images" / "ch07"
NL = "\n"


def fig01() -> None:
    fig, ax = dg.canvas(13.0, 8.0)

    dg.box(ax, 12, 62, 17, 13, "键 k", fc=dg.BLUE_BG, ec=dg.BLUE, tc=dg.BLUE,
           size=9.0)
    dg.box(ax, 40, 62, 18, 13, "读：W·k", fc=dg.PURPLE_BG, ec=dg.PURPLE,
           tc=dg.PURPLE, size=9.0)
    dg.box(ax, 66, 62, 16, 13, "残差", fc=dg.ORANGE_BG, ec=dg.ORANGE,
           tc=dg.ORANGE, size=9.0)
    dg.box(ax, 88, 62, 16, 13, "输出 z", fc="white", ec=dg.LINE, size=9.0)

    dg.box(ax, 40, 30, 18, 13, "写回 W", fc=dg.GREEN_BG, ec=dg.GREEN,
           tc=dg.GREEN, size=9.0)
    dg.box(ax, 66, 30, 16, 13, "值 v", fc="white", ec=dg.LINE, size=9.0)

    dg.arrow(ax, (20.7, 62), (30.8, 62), color=dg.GREY, lw=1.0)
    dg.arrow(ax, (49.2, 62), (57.8, 62), color=dg.PURPLE, lw=1.0)
    dg.arrow(ax, (74.2, 62), (79.8, 62), color=dg.ORANGE, lw=1.0)
    dg.arrow(ax, (66, 55.4), (57, 37), color=dg.ORANGE, lw=1.0, rad=0.15,
             label="带键方向", lsize=7.8, loff=(-7.5, 3))
    dg.arrow(ax, (66, 36.5), (49.2, 36.5), color=dg.GREEN, lw=1.0)
    dg.arrow(ax, (40, 43.2), (40, 55.4), color=dg.GREEN, lw=1.0,
             ls=(0, (4, 2.5)))
    dg.text(ax, 44, 49, "更新后的 W", size=8.0, color=dg.GREEN, ha="left")

    dg.text(ax, 50, 12, "读是矩阵乘，写是秩一外积，两者都是 d×d 规模", size=8.4,
            color=dg.GREY)

    dg.save(fig, OUT / "fig01.png")


if __name__ == "__main__":
    fig01()
